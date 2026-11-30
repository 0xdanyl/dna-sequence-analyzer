trancription_dictionary = {
    "A": "U",
    "T": "A",
    "C": "G",
    "G": "C"
} 

dna_input = input("DNA sequence: ").upper() 

def transcribe(dna): 
    rna = ""
    for nucleotide in dna: 
        rna += trancription_dictionary[nucleotide]
    return rna 



print(transcribe(dna_input)) 
