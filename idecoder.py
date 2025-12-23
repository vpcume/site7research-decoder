import sys
def number_to_letter(n: int) -> str:
    if not 1 <= n <= 26:
        return ''
    return chr(ord('a') + n - 1)
file_path = 'codei.txt'
ciper_text = sys.argv[1]
moms = ciper_text.splitlines()
for mom in moms:
    words = mom.split('=')
    #print(words)
    dwords = []
    for word in words:
        letters = word.split('-')
        dlet = []
        for letter in letters:
            lletter = letter.strip()
            isums = lletter.split(' ')
            #print(isums)
            tols = []
            for isum in isums:
                tol = 0
                for i in isum:
                    if i == '/':
                        tol += 5
                    if i == '\\':
                        tol -= 1
                    if i == 'o':
                        tol *= -1
                    if i == "\n":
                        print("\n")
                tols.append(tol)
            #print(sum(tols))
            #print(number_to_letter(sum(tols)))
            dlet.append(number_to_letter(sum(tols)))
        dwords.append(''.join(dlet))
    decoded_text = ' '.join(dwords)
    print(decoded_text)