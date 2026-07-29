contacts={}
def add_contact(name,phone):
    contacts[name]=phone
def search_contact(name):
    return contacts.get(name,"Contact not found")
if __name__=="__main__":
    add_contact("Alice","123-456-7890")
    add_contact("Bob","987-654-3210")
    print("Alice's number:",search_contact("Alice"))
    print("Search chris:",search_contact("chris"))