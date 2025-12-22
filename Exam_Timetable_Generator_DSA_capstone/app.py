from flask import Flask, render_template, request, jsonify
import pandas as pd
import networkx as nx
import io
from collections import defaultdict
import math

app = Flask(__name__)

# --- NEW, SIMPLIFIED GRAPH CREATION LOGIC ---
def create_conflict_graph(batches_df, courses_df):
    """
    Creates a conflict graph where nodes are COURSES.
    An edge exists between two courses if any single batch takes both.
    This is the classic model for "one slot per day" scheduling.
    """
    G = nx.Graph()
    all_courses = courses_df['course_code'].tolist()
    G.add_nodes_from(all_courses)
    
    # For each batch, create conflicts between all the courses they take.
    for _, row in batches_df.iterrows():
        batch_courses = row['courses']
        # Create an edge between every pair of courses in this batch's list.
        for i in range(len(batch_courses)):
            for j in range(i + 1, len(batch_courses)):
                G.add_edge(batch_courses[i], batch_courses[j])
                
    return G

# --- NEW, SIMPLIFIED TIMETABLE GENERATION LOGIC ---
def generate_timetable(batches_df, courses_df, conflict_graph):
    """
    Generates the timetable by coloring the course-based conflict graph.
    Each color directly corresponds to a day.
    """
    # Create a helper map to know which batches take which course.
    course_to_batches = defaultdict(list)
    for _, row in batches_df.iterrows():
        batch_id = row['batch_id']
        for course in row['courses']:
            course_to_batches[course].append(batch_id)

    # Color the graph. Each color represents a distinct day.
    if not conflict_graph.nodes():
        return {"grid": {}, "batches": [], "slots": [], "course_names": {}}
    
    coloring = nx.coloring.greedy_color(conflict_graph, strategy="largest_first")
    num_days = max(coloring.values()) + 1

    # Dynamically generate the list of day names.
    day_names = [f"Day {i+1}" for i in range(num_days)]
    day_map = {i: day_names[i] for i in range(num_days)}

    # Build the grid structure for the output.
    batch_ids = sorted(list(batches_df['batch_id']))
    grid_data = {day: {batch: None for batch in batch_ids} for day in day_names}

    # Populate the grid using the coloring result.
    for course, color in coloring.items():
        day_name = day_map[color]
        # Find all batches that take this course.
        batches_for_this_course = course_to_batches[course]
        for batch_id in batches_for_this_course:
            grid_data[day_name][batch_id] = course

    course_names = courses_df.set_index('course_code')['course_name'].to_dict()

    return {
        "grid": grid_data,
        "batches": batch_ids,
        "slots": day_names, # The slots are now just the days.
        "course_names": course_names
    }

# --- Flask Routes (Updated to use the new functions) ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    if 'batches_file' not in request.files or 'courses_file' not in request.files:
        return jsonify({'error': 'Missing required files'}), 400
    
    batches_file = request.files['batches_file']
    courses_file = request.files['courses_file']

    try:
        # Robustly read the batches file
        batches_text = io.StringIO(batches_file.stream.read().decode("UTF8")).read()
        lines = batches_text.strip().splitlines()[1:]
        data_list = []
        for line in lines:
            parts = line.split(',', 1)
            if len(parts) == 2:
                batch_id = parts[0].strip()
                courses = [course.strip() for course in parts[1].split(',')]
                data_list.append({'batch_id': batch_id, 'courses': courses})
        batches_df = pd.DataFrame(data_list)
        
        courses_df = pd.read_csv(io.StringIO(courses_file.stream.read().decode("UTF8")))

        # --- NEW, SIMPLER WORKFLOW ---
        # 1. Create the course-based conflict graph.
        conflict_graph = create_conflict_graph(batches_df, courses_df)
        
        # 2. Generate the timetable directly from the graph coloring.
        timetable_data = generate_timetable(batches_df, courses_df, conflict_graph)

        return jsonify(timetable_data)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)