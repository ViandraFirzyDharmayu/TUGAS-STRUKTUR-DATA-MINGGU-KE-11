import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.animation as animation
import numpy as np
import pygame
import time
import sys
from matplotlib.patches import FancyBboxPatch
import random

class QueueVisualizer:
    def __init__(self):
        plt.style.use('dark_background')
        self.fig, self.ax = plt.subplots(figsize=(14, 8))
        self.ax.set_xlim(0, 10)
        self.ax.set_ylim(0, 8)
        self.ax.axis('off')
        
    def draw_queue_array(self, data, front, rear, max_size=8, title="Circular Array Queue"):
        self.ax.clear()
        self.ax.set_xlim(0, 10)
        self.ax.set_ylim(0, 8)
        self.ax.axis('off')
        
        # Title
        self.ax.text(5, 7.5, title, ha='center', va='center', fontsize=16, 
                    bbox=dict(boxstyle="round,pad=0.3", facecolor='cyan', alpha=0.8))
        
        # Draw circular array boxes
        center_x, center_y = 5, 4
        radius = 3.5
        angles = np.linspace(0, 2*np.pi, max_size, endpoint=False)
        
        for i in range(max_size):
            angle = angles[i]
            x = center_x + radius * np.cos(angle)
            y = center_y + radius * np.sin(angle)
            
            # Box color based on status
            if i < front or i > rear:
                color = 'gray'
                alpha = 0.3
            elif i == front:
                color = 'green'
                alpha = 0.8
            elif i == rear:
                color = 'red'
                alpha = 0.8
            else:
                color = 'lightblue'
                alpha = 0.7
                
            box = FancyBboxPatch((x-0.4, y-0.2), 0.8, 0.4, 
                               boxstyle="round,pad=0.1", 
                               facecolor=color, alpha=alpha,
                               edgecolor='white', linewidth=2)
            self.ax.add_patch(box)
            
            # Text
            value = data[i] if i < len(data) else None
            text = str(value) if value is not None else ""
            self.ax.text(x, y, text, ha='center', va='center', 
                        fontsize=12, fontweight='bold', color='black')
        
        # Front and Rear pointers
        if front < len(data):
            angle_f = angles[front]
            xf = center_x + (radius+0.3) * np.cos(angle_f)
            yf = center_y + (radius+0.3) * np.sin(angle_f)
            self.ax.text(xf, yf, "FRONT", ha='center', va='center', 
                        fontsize=12, color='green', fontweight='bold')
        
        if rear < len(data):
            angle_r = angles[rear]
            xr = center_x + (radius+0.3) * np.cos(angle_r)
            yr = center_y + (radius+0.3) * np.sin(angle_r)
            self.ax.text(xr, yr, "REAR", ha='center', va='center', 
                        fontsize=12, color='red', fontweight='bold')
        
        plt.pause(0.5)
        plt.draw()

# KASUS 1: PRINTER QUEUE
def case1_printer_queue():
    print("🎨 KASUS 1: ANTrian PRINTER")
    vis = QueueVisualizer()
    
    queue_data = []
    operations = [
        ("enqueue('laporan.pdf')", "laporan.pdf"),
        ("enqueue('tugas.docx')", "tugas.docx"),
        ("enqueue('foto.jpg')", "foto.jpg"),
        ("dequeue() → laporan.pdf", None),
        ("dequeue() → tugas.docx", None),
        ("dequeue() → foto.jpg", None)
    ]
    
    for op, item in operations:
        vis.ax.text(5, 1, f"Operasi: {op}", ha='center', va='center', 
                   fontsize=14, bbox=dict(boxstyle="round,pad=0.3", 
                                        facecolor='yellow', alpha=0.8))
        vis.draw_queue_array(queue_data, 0, len(queue_data)-1 if queue_data else 0)
        
        if "enqueue" in op and item:
            queue_data.append(item)
        elif "dequeue" in op and queue_data:
            queue_data.pop(0)
        
        plt.pause(2)

# KASUS 2: HOT POTATO
def case2_hot_potato():
    print("🎨 KASUS 2: HOT POTATO")
    vis = QueueVisualizer()
    
    names = ['Ali', 'Budi', 'Citra', 'Dedi', 'Eka']
    queue_data = names.copy()
    num = 3
    
    vis.ax.text(5, 1, f"Hot Potato: oper {num}x, lalu singkirkan", 
               ha='center', fontsize=14, color='orange')
    
    for i in range(len(names)-1):
        vis.draw_queue_array(queue_data, 0, len(queue_data)-1)
        
        # Simulate passing (rotate)
        for _ in range(num):
            first = queue_data.pop(0)
            queue_data.append(first)
            vis.draw_queue_array(queue_data, 0, len(queue_data)-1)
            plt.pause(0.8)
        
        # Eliminate
        eliminated = queue_data.pop(0)
        vis.ax.text(5, 0.5, f"ELIMINATED: {eliminated}", 
                   ha='center', fontsize=16, color='red', fontweight='bold')
        plt.pause(2)
    
    vis.ax.text(5, 0.5, f"WINNER: {queue_data[0]}", 
               ha='center', fontsize=20, color='gold', fontweight='bold')
    vis.draw_queue_array(queue_data, 0, 0)

# KASUS 3: RUMAH SAKIT PRIORITY
def case3_rs_priority():
    print("🎨 KASUS 3: ANTRIAN RUMAH SAKIT")
    vis = QueueVisualizer()
    
    patients = [
        ("Budi (prioritas 3)", 3, "lightgreen"),
        ("Ani (prioritas 0)", 0, "red"),
        ("Citra (prioritas 2)", 2, "orange"),
        ("Dedi (prioritas 0)", 0, "red"),
        ("Eka (prioritas 1)", 1, "yellow")
    ]
    
    # Simulate priority queue (lower number = higher priority)
    priority_queue = []
    
    for name, prio, color in patients:
        priority_queue.append((name, prio))
        vis.ax.text(5, 1, f"Enqueue: {name}", ha='center', fontsize=14, color=color)
        vis.draw_queue_array([p[0] for p in priority_queue], 0, len(priority_queue)-1)
        plt.pause(1.5)
    
    vis.ax.text(5, 1, "DEQUEUE by PRIORITY (0=tertinggi)", 
               ha='center', fontsize=14, color='white')
    
    # Sort by priority then FIFO
    priority_queue.sort(key=lambda x: (x[1], priority_queue.index(x)))
    
    for i, (name, prio) in enumerate(priority_queue):
        vis.ax.text(5, 0.5, f"Layani: {name}", 
                   ha='center', fontsize=16, color='lime')
        vis.draw_queue_array([priority_queue[j][0] for j in range(i, len(priority_queue))], 
                           0, len(priority_queue)-i-1)
        plt.pause(2)

# KASUS 4: BFS ANIMATION
def case4_bfs():
    print("🎨 KASUS 4: BFS GRAPH TRAVERSAL")
    vis = QueueVisualizer()
    
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [], 'E': ['F'], 'F': []
    }
    
    queue = ['A']
    visited = ['A']
    
    vis.ax.text(5, 1, "BFS: Level by Level Exploration", 
               ha='center', fontsize=14, color='cyan')
    
    step = 0
    while queue:
        vis.draw_queue_array(queue + visited[-3:], 0, len(queue)-1, title=f"BFS Step {step}")
        
        current = queue.pop(0)
        visited.append(current)
        
        for neighbor in graph.get(current, []):
            if neighbor not in visited and neighbor not in queue:
                queue.append(neighbor)
        
        step += 1
        plt.pause(2)
    
    vis.ax.text(5, 0.5, f"Traversal: {' → '.join(visited)}", 
               ha='center', fontsize=16, color='gold')

# KASUS 5: LOKET BANDARA
def case5_bandara():
    print("🎨 KASUS 5: SIMULASI LOKET BANDARA")
    vis = QueueVisualizer()
    
    queue = []
    agents = [None, None]  # 2 agen
    tick = 0
    
    for tick in range(12):
        # Random arrival
        if random.random() < 0.4:
            passenger = f"P{tick+1}"
            queue.append(passenger)
        
        vis.ax.text(5, 1, f"Tick {tick} | Queue: {len(queue)} | Agents: {sum(1 for a in agents if a)}", 
                   ha='center', fontsize=14)
        
        # Update agents
        for i in range(len(agents)):
            if agents[i] is None and queue:
                agents[i] = queue.pop(0)
            elif agents[i]:
                # Service complete (random)
                if random.random() < 0.3:
                    agents[i] = None
        
        vis.draw_queue_array(queue + agents, 0, len(queue)-1, title="Bandara Queue")
        plt.pause(1.5)

# MAIN EXECUTION
def main():
    print("🚀 QUEUE VISUALIZER - 5 KASUS IMPLEMENTASI")
    print("="*50)
    
    cases = [
        ("1. Printer Queue", case1_printer_queue),
        ("2. Hot Potato", case2_hot_potato),
        ("3. RS Priority", case3_rs_priority),
        ("4. BFS", case4_bfs),
        ("5. Bandara", case5_bandara)
    ]
    
    for title, case_func in cases:
        input(f"\n⏸️  Tekan ENTER untuk {title}...")
        case_func()
        plt.clf()
    
    plt.show()

if __name__ == "__main__":
    main()

