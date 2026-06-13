import math
import os
import time
import concurrent.futures

n = 100
prog = 50
num_workers = 2

def generate_chunk(start, end):
    lines = []
    for i in range(start, end):
        if i % 2 == 0:
            lines.append(f'  else if (n == {i}) printf("Even");\n')
        else:
            lines.append(f'  else if (n == {i}) printf("Odd");\n')
    return "".join(lines)

def main():
    text = 'void isEven(int n) {\n  if (n == 0) printf("Even");\n'
    
    chunk_size = math.ceil(n / num_workers)
    futures = []
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_workers) as executor:
        
        for i in range(num_workers):
            start = 1 + (i * chunk_size)
            end = min(1 + ((i + 1) * chunk_size), n + 1)
            
            if start < end:
                futures.append(executor.submit(generate_chunk, start, end))
        
        completed = 0
        total_tasks = len(futures)
        
        while completed < total_tasks:
            completed = sum(1 for f in futures if f.done())
            size = math.floor((prog * completed) / total_tasks)
            
            os.system("cls" if os.name == "nt" else "clear")
            print(f"[{size * '#'}{(prog - size) * '-'}]")
            
            time.sleep(0.1) 
            
        for future in futures:
            text += future.result()
            
    text += "}\n"
    
    with open("isEven_Thread.txt", "w") as f:
        f.write(text)

if __name__ == "__main__":
    main()