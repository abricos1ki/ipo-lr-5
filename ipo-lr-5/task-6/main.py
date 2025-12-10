for s in open('text.txt'): 
    if len(s.strip())>5: 
        open('output.txt','a').write(s)