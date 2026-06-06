#_________________________________________
#MY ART GALLERY COLLECTION MANAGER
#_________________________________________

class ArtGallery:
    def __init__(self,name,location):
        self.name = name
        self.location = location

        self.collection = []
        print(f"Welcome to {self.name} , Art Gallery")
        print(f"It's location is {self.location}")
        print("Art Gallery collection is ready")
# Add an artwork to the collection
    def add_artwork(self,artwork):
        self.collection.append(artwork)
        print(f"{artwork} has been added to the collection!")


# Remove an artwork from the collection
    def remove_artwork(self,artwork):
        if artwork in self.collection:
            self.collection.remove(artwork)
            print(f"{artwork} has been removed from the collection!")
        else:
            print(f"{artwork} is not in the collection.")

# display all the artworks in the collection
    def display_collection(self):
        if self.collection:
            print(f" {self.name} --> Art Gallery Collection: ")

            if self.collection:
                for i, artwork in enumerate(self.collection, 1):
                    print(f"  {i}. {artwork}")
        else:
            print("  No artworks yet. Add some!")


# Destructor
    def __del__(self):
        print(f"Thank you for visiting {self.name} Art Gallery. Goodbye!")

# Object creation
gallery = ArtGallery("The Modern Art", "New York")

# Art Gallery Menu
while True:
    print("\nMenu:")
    print("1. Add Artwork")
    print("2. Remove Artwork")
    print("3. Display Collection")
    print("4. Exit & Delete Gallery")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        artwork = input("Enter the name of the artwork to add: ")
        gallery.add_artwork(artwork)
    elif choice == '2':
        artwork = input("Enter the name of the artwork to remove: ")
        gallery.remove_artwork(artwork)
    elif choice == '3':
        gallery.display_collection()
    elif choice == '4':
        print("Exiting the Art Gallery Collection Manager. Goodbye!")
        del gallery
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
