contacts = []
while True:
    print("1. Ajouter un conctact")
    print("2. Afficher tous les contacts")
    print("3. Rechercher des conctacts")
    print("4. Supprimer contact")
    print("5.  Quitter")
    choix = input("Quelle est votre choix :   ")
    if choix == "1":
        nom = input(" Quelle est votre nom :   ")
        prenom = input(" Quelle est votre prenom :   ")
        numero = (input("Quelle est votre numero:    "))
        email = input("Quelle est votre email:  ")
        contacts.append({"nom" : nom, "prenom" : prenom, "numero" : numero, "email": email})
        print("Contacts creer avec succès !.")
    if choix == "2":
        if not contacts:
            print("Aucun contact(s) inexistant(s)")
        else:
            for i, contact in enumerate(contacts):
                print(f"{i + 1}, {contact["nom"]}, {contact["prenom"]}, {contact["numero"]}, {contact["email"]}")
    if choix == "3":
        indice = input("Quelle est ton nom : ") 
        contact_trouver = [contact for contact in contacts if contact["nom"].lower() == indice.lower()] 
        for i, contact in enumerate(contacts):
         print(f"  {contact_trouver}  ")
        if contact_trouver not in contact:
            print("Aucun contact trouver")
    if choix == "4":
     nom_supprimer = input("Quelle est votre nom : ")
     contact_a_supprimer = [contact for contact in contacts if contact['nom'].lower() == nom_supprimer.lower()]
     if contact_a_supprimer:
            contacts.remove(contact_a_supprimer[0])
            print("Contact supprimer avec succès")
     else:    
         print("Aucun contact retrouvé.")                                             
    if choix == "5":
         break      
    
