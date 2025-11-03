from nltk.tokenize import RegexpTokenizer

# tk = RegexpTokenizer('\s+', gaps=True)
#
# gfg = 'I love python'
#
# geek = tk.tokenize(gfg)
#
# print(geek)

tk = RegexpTokenizer('\s+', gaps=True)

text = ('i liked this headset and i like your website https://stackoverflow.com/questions/31088509/identifying-dates-in-strings-using-nltk'
        ' and enjoyed!!! using it but it ran off battery in 21/12/5 and never charged again. its good but...')

tokenz_list = tk.tokenize(text)

# Dates
for word in tokenz_list:
    if word.count('/') == 2:
        y, m, d = word.split('/')
        y, m, d = int(y), int(m), int(d)
        if y in range(2025) or y in range(25):
            if m in range(1, 13):
                if d in range(1, 32):
                    print(f'{y}/{m}/{d}')




# URL
for word in tokenz_list:
    if word.count('/') > 2 and ( '.com' in word or '.ir' in word):
        print(word)


# punctuations
for word in tokenz_list:
    if '...' in word or '!!!' in word:
        print(word)