from flask import Flask, render_template, request
import time
import networkx as nx
import matplotlib.pyplot as plt
import os

from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.dijkstra import dijkstra
from algorithms.astar import astar

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/run', methods=['POST'])
def run_algorithm():
    try:
        num_edges = int(request.form['num_edges'])
        start = request.form['start']
        end = request.form['end']
        algorithm = request.form['algorithm']

        graph = {}
        edges = []
        for i in range(num_edges):
            src = request.form[f'src{i}']
            dest = request.form[f'dest{i}']
            weight = float(request.form[f'weight{i}'])

            if src not in graph:
                graph[src] = {}
            if dest not in graph:
                graph[dest] = {}
            graph[src][dest] = weight
            graph[dest][src] = weight  # undirected graph
            edges.append((src, dest, weight))

        start_time = time.perf_counter()

        if algorithm == 'BFS':
            path, cost = bfs(graph, start, end)
        elif algorithm == 'DFS':
            path, cost = dfs(graph, start, end)
        elif algorithm == 'Dijkstra':
            path, cost = dijkstra(graph, start, end)
        elif algorithm == 'A*':
            path, cost = astar(graph, start, end)
        else:
            path, cost = [], 0

        end_time = time.perf_counter()
        exec_time = round((end_time - start_time) * 1000, 6)

        # --- Visualization Section ---
        G = nx.Graph()
        for src, dest, weight in edges:
            G.add_edge(src, dest, weight=weight)

        pos = nx.spring_layout(G, seed=42)
        plt.figure(figsize=(6, 5))
        nx.draw(G, pos, with_labels=True, node_size=800, node_color="lightgray", font_size=10)
        nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): d['weight'] for u, v, d in G.edges(data=True)})

        # Highlight the path in red
        if path and len(path) > 1:
            path_edges = list(zip(path, path[1:]))
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=3)
            nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='orange')

        os.makedirs("static", exist_ok=True)
        img_path = "static/graph.png"
        plt.savefig(img_path)
        plt.close()

        return render_template('result.html',
                               path=path,
                               cost=cost,
                               algorithm=algorithm,
                               time=exec_time,
                               start=start,
                               end=end,
                               graph_image=img_path)
    except Exception as e:
        return render_template('result.html', error=f"Error: {e}")

if __name__ == '__main__':
    app.run(debug=True)
