def anagrama(palabra1, palabra2):
    p1 = palabra1.lower()
    p2 = palabra2.lower()
    
    if p1 == p2:
        return False
    
    return sorted(p1) == sorted(p2)

palabra1 = input("Introduce tu primer palabra: ")
palabra2 = input("Introduce tu segunda palabra: ")
if anagrama(palabra1,palabra2):
    print("Es un anagrama")
else:
    print("No es un anagrama")
