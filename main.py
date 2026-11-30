transcription_dictionary = {
    "A": "U",
    "T": "A",
    "C": "G",
    "G": "C"
} 

dna_input = input("DNA sequence: ").upper() 

def transcribe(dna): 
    rna = ""
    for nucleotide in dna: 
        if nucleotide in transcription_dictionary: 
            rna += transcription_dictionary[nucleotide]
        else: 
            print("Invalid Nucleotide:", nucleotide)
            return ""
    return rna 



print(transcribe(dna_input)) 

