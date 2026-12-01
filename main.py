'''Main file containing transcription function'''

# dictionary containing DNA and RNA nucleotides 
# the key is the DNA nucleotide and the value is the corresponding RNA nucleotide 
transcription_dictionary = {
    "A": "U",
    "T": "A",
    "C": "G",
    "G": "C"
} 

dna_input = input("DNA sequence: ").upper() 

# main transcription function 
def transcribe(dna): 
    rna = ""

    # iterates through DNA to find its corresponding RNA nucleotide
    for nucleotide in dna: 
        if nucleotide in transcription_dictionary: 
            rna += transcription_dictionary[nucleotide]

        else: # returns invalid nucleotide if found
            print("Invalid Nucleotide:", nucleotide)
            return ""
        
    return rna 


print(transcribe(dna_input)) 

