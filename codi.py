import pydoc
tipus = input("Quin tipus vols explorar? str/list/dict/set/tuple: ").strip().lower()
mapa = {
    "str": str, 
    "list": list, 
    "dict": dict, 
    "set": set, 
    "tuple": tuple
}
objecte = mapa.get(tipus)
if objecte:
    print(f"\nMètodes disponibles per a '{tipus}':")
    
  
    for metode in dir(objecte):
        if not metode.startswith("__"):
            print(f"- {metode}")
    print()
else:
    print("Tipus no reconegut.")
