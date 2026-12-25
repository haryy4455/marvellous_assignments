def ChkVowel(Ch):
    if Ch == 'a' or Ch == 'e' or Ch == 'i' or Ch == 'o' or Ch == 'u':
        return True
    else:
        return False

def main():
    Value = input("Enter character: ")

    ans = ChkVowel(Value)

    if ans == True:
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()
    