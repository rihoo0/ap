import numpy as np

def solve_tabulation(items, capacity):
    taken = []
    table = np.zeros((len(items)+1,capacity+1), dtype=int)

    def fill_table():
        n = len(items) - 1
        if n < 0:
            return 0
        
        table.insert((items[n].value, items[n]. weight))
        table.append((items[n - 1].value, items[n - 1]. weight))
        
        w = capacity
        for objetos in range(0, len(items) - 2):
            if items[objetos].weight > w:
                table.append((items[n].value, items[n]. weight))
            
            else:
                table.append(max((items[n - 1], w - items[n].weight), (items[n - 1], w)))
        
        
        
        
        
        
        
        return

    def fill_taken():
        return

    fill_table()
    fill_taken()
    return table, taken
