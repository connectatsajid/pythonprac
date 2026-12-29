import shelve

shelf_file = shelve.open("mycats")
shelf_file["cats"] = ["Tom", "Sammy", "Pooka"]
shelf_file.close()

shelf_file = shelve.open("mycats")
kitties = shelf_file["cats"]
print(kitties)
print(list(shelf_file.keys()))
print(list(shelf_file.values()))
shelf_file.close()
