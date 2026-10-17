# Resuelve aqui el ejercicio
def solve(p, q):
    mem = {}
    
    
    def t(p, q):
        key = p
        if p == q:
            mem[key] = 1
            return 1
        
        if key in mem:
            return mem[key]
        
        sumatorio = 0
        for i in range(p, q):
            k = i
            sumatorio += (t(p, k) + t(k + 1, q))
        
        valor = max(t(p + 1, q), sumatorio)
        
        mem[key] = valor
        
        return mem[key]
    
    
    
    
    
    
    t(p, q)
    
    
    
    
    return mem[key]



