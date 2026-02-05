#3️⃣ Write a program to count the number of vowels and consonants in a string.

def countvowels():
    vowels = "aeiouAEIOU"

    text = input("Enter a String")
    vowels_count = 0
    consosnant_count = 0
    vowels_found = []
    consoant_found = []
    for char in text:
         if char in vowels:
             vowels_count+=1
             vowels_found.append(char)
         else:
             consosnant_count+=1
             consoant_found.append(char)
    print(text)
    print("Vowels found : ",''.join(vowels_found))
    print("Consonants found : ",''.join(consoant_found))
    print("Total vowels : ",vowels_count)
    print("Total consoants : ",consosnant_count)
countvowels()
