from window import Line, Point

class Cell:
    def __init__(self, window=None):
        self.__win = window
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.x1 = -1
        self.y1 = -1
        self.x2 = -1
        self.y2 = -1
        self.visited = False
        
    def draw(self, x1, y1, x2, y2):
        if self.__win is None:
            return 

        self.x1 = x1 
        self.y1 = y1
        self.x2 = x2 
        self.y2 = y2 

        if self.has_left_wall:
            fill_color = "black"
        else:
            fill_color = "#d9d9d9"
        
        line = Line(Point(x1, y1), Point(x1, y2))
        self.__win.draw_line(line, fill_color)

        if self.has_top_wall:
            fill_color = "black"
        else:
            fill_color = "#d9d9d9"
        
        line = Line(Point(x1, y1), Point(x2, y1))
        self.__win.draw_line(line, fill_color)

        if self.has_right_wall:
             fill_color = "black"
        else:
            fill_color = "#d9d9d9"
        
        line = Line(Point(x2, y1), Point(x2, y2))
        self.__win.draw_line(line, fill_color)

        if self.has_bottom_wall:
            fill_color = "black"
        else:
            fill_color = "#d9d9d9"

        line = Line(Point(x1, y2), Point(x2, y2))
        self.__win.draw_line(line, fill_color)
        
    def draw_move(self, to_cell, undo=False):
        if self.__win is None:
            return

        x_center_1 = (self.x1 + self.x2) / 2 
        y_center_1 = (self.y1 + self.y2) / 2 

        x_center_2 = (to_cell.x1 + to_cell.x2) / 2 
        y_center_2 = (to_cell.y1 + to_cell.y2) / 2 

        p1 = Point(x_center_1, y_center_1)
        p2 = Point(x_center_2, y_center_2)

        path_line = Line(p1, p2)

        if undo == False:
            color = "red"
        else:
            color = "gray"

        self.__win.draw_line(path_line, color)

