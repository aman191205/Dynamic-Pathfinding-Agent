import pygame
import random
import math
import time
from queue import PriorityQueue

pygame.init()

WIDTH = 900
HEIGHT = 700
GRID_AREA = 600
PANEL = 300
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dynamic Pathfinding Agent")

WHITE = (255,255,255)
BLACK = (0,0,0)
GRAY = (200,200,200)
GREEN = (0,255,0)
RED = (255,0,0)
BLUE = (0,0,255)
YELLOW = (255,255,0)
ORANGE = (255,165,0)
PURPLE = (160,32,240)

FONT = pygame.font.SysFont("Arial",18)

class Node:
    def __init__(self,row,col,size,rows):
        self.row=row
        self.col=col
        self.x=row*size
        self.y=col*size
        self.color=WHITE
        self.neighbors=[]
        self.size=size
        self.rows=rows
    def get_pos(self):
        return self.row,self.col
    def is_barrier(self):
        return self.color==BLACK
    def reset(self):
        self.color=WHITE
    def make_start(self):
        self.color=ORANGE
    def make_end(self):
        self.color=PURPLE
    def make_barrier(self):
        self.color=BLACK
    def make_visited(self):
        self.color=RED
    def make_frontier(self):
        self.color=YELLOW
    def make_path(self):
        self.color=GREEN
    def draw(self,win):
        pygame.draw.rect(win,self.color,(self.x,self.y,self.size,self.size))
    def update_neighbors(self,grid):
        self.neighbors=[]
        if self.row<self.rows-1 and not grid[self.row+1][self.col].is_barrier():
            self.neighbors.append(grid[self.row+1][self.col])
        if self.row>0 and not grid[self.row-1][self.col].is_barrier():
            self.neighbors.append(grid[self.row-1][self.col])
        if self.col<self.rows-1 and not grid[self.row][self.col+1].is_barrier():
            self.neighbors.append(grid[self.row][self.col+1])
        if self.col>0 and not grid[self.row][self.col-1].is_barrier():
            self.neighbors.append(grid[self.row][self.col-1])

def manhattan(p1,p2):
    x1,y1=p1
    x2,y2=p2
    return abs(x1-x2)+abs(y1-y2)

def euclidean(p1,p2):
    x1,y1=p1
    x2,y2=p2
    return math.sqrt((x1-x2)**2+(y1-y2)**2)

def make_grid(rows,width):
    grid=[]
    size=width//rows
    for i in range(rows):
        grid.append([])
        for j in range(rows):
            node=Node(i,j,size,rows)
            grid[i].append(node)
    return grid

def draw_grid(win,rows,width):
    size=width//rows
    for i in range(rows):
        pygame.draw.line(win,GRAY,(0,i*size),(width,i*size))
        pygame.draw.line(win,GRAY,(i*size,0),(i*size,width))

def draw(win,grid,rows,width,metrics,algo,heuristic,dynamic,goal_mode):
    win.fill(WHITE)
    for row in grid:
        for node in row:
            node.draw(win)
    draw_grid(win,rows,width)
    pygame.draw.rect(win,(240,240,240),(GRID_AREA,0,PANEL,HEIGHT))
    y=20
    texts=[
        f"Algorithm: {algo}",
        f"Heuristic: {heuristic}",
        f"Dynamic: {'ON' if dynamic else 'OFF'}",
        f"Goal Mode: {'ON' if goal_mode else 'OFF'}",
        f"Nodes Visited: {metrics['nodes']}",
        f"Path Cost: {metrics['cost']}",
        f"Time (ms): {metrics['time']:.2f}",
        "Keys:",
        "1: A*",
        "2: GBFS",
        "M: Manhattan",
        "E: Euclidean",
        "D: Toggle Dynamic",
        "G: Move Goal",
        "R: Random Map",
        "C: Clear",
        "SPACE: Start"
    ]
    for t in texts:
        label=FONT.render(t,1,BLACK)
        win.blit(label,(GRID_AREA+20,y))
        y+=30
    pygame.display.update()

def get_clicked(pos,rows,width):
    size=width//rows
    x,y=pos
    row=x//size
    col=y//size
    return row,col

def reconstruct(came_from,current,start,draw_func):
    path=[]
    while current in came_from:
        current=came_from[current]
        if current!=start:
            current.make_path()
            path.append(current)
        draw_func()
    return path

def search(draw_func,grid,start,end,algo,heuristic):
    count=0
    open_set=PriorityQueue()
    open_set.put((0,count,start))
    came_from={}
    g={node:float("inf") for row in grid for node in row}
    g[start]=0
    f={node:float("inf") for row in grid for node in row}
    f[start]=0
    open_hash={start}
    nodes=0
    while not open_set.empty():
        current=open_set.get()[2]
        open_hash.remove(current)
        nodes+=1
        if current==end:
            path=reconstruct(came_from,end,start,draw_func)
            return True,path,nodes
        for neighbor in current.neighbors:
            temp_g=g[current]+1
            if heuristic=="Manhattan":
                h=manhattan(neighbor.get_pos(),end.get_pos())
            else:
                h=euclidean(neighbor.get_pos(),end.get_pos())
            if algo=="A*":
                temp_f=temp_g+h
            else:
                temp_f=h
            if temp_f<f[neighbor]:
                came_from[neighbor]=current
                g[neighbor]=temp_g
                f[neighbor]=temp_f
                if neighbor not in open_hash:
                    count+=1
                    open_set.put((f[neighbor],count,neighbor))
                    open_hash.add(neighbor)
                    neighbor.make_frontier()
        draw_func()
        if current!=start:
            current.make_visited()
    return False,[],nodes

def random_map(grid,density,start,end):
    for row in grid:
        for node in row:
            if node!=start and node!=end:
                node.reset()
                if random.random()<density:
                    node.make_barrier()

def main():
    rows=30
    grid=make_grid(rows,GRID_AREA)
    start=grid[0][0]
    end=grid[rows-1][rows-1]
    start.make_start()
    end.make_end()
    algo="A*"
    heuristic="Manhattan"
    dynamic=False
    goal_mode=False
    metrics={"nodes":0,"cost":0,"time":0}
    run=True
    searching=False
    while run:
        draw(WIN,grid,rows,GRID_AREA,metrics,algo,heuristic,dynamic,goal_mode)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run=False
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_1:
                    algo="A*"
                if event.key==pygame.K_2:
                    algo="GBFS"
                if event.key==pygame.K_m:
                    heuristic="Manhattan"
                if event.key==pygame.K_e:
                    heuristic="Euclidean"
                if event.key==pygame.K_d:
                    dynamic=not dynamic
                if event.key==pygame.K_g:
                    goal_mode=not goal_mode
                if event.key==pygame.K_r:
                    random_map(grid,0.3,start,end)
                if event.key==pygame.K_c:
                    grid=make_grid(rows,GRID_AREA)
                    start=grid[0][0]
                    end=grid[rows-1][rows-1]
                    start.make_start()
                    end.make_end()
                if event.key==pygame.K_SPACE and not searching:
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)
                    t1=time.time()
                    searching=True
                    found,path,nodes=search(lambda: draw(WIN,grid,rows,GRID_AREA,metrics,algo,heuristic,dynamic,goal_mode),grid,start,end,algo,heuristic)
                    t2=time.time()
                    metrics["nodes"]=nodes
                    metrics["cost"]=len(path)
                    metrics["time"]=(t2-t1)*1000
                    searching=False
            if pygame.mouse.get_pressed()[0]:
                pos=pygame.mouse.get_pos()
                if pos[0]<GRID_AREA:
                    row,col=get_clicked(pos,rows,GRID_AREA)
                    node=grid[row][col]
                    if goal_mode and node!=start:
                        end.reset()
                        end=node
                        end.make_end()
                        goal_mode=False
                    elif node!=start and node!=end:
                        node.make_barrier()
            if pygame.mouse.get_pressed()[2]:
                pos=pygame.mouse.get_pos()
                if pos[0]<GRID_AREA:
                    row,col=get_clicked(pos,rows,GRID_AREA)
                    node=grid[row][col]
                    if node!=start and node!=end:
                        node.reset()
    pygame.quit()

main()