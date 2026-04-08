import webbrowser
print('''1.google
2.python program
3.youtube
4.amazon ''')
i=int(input('enter a choice which yo want open  ? 1 or 2 or 3 or 4 : '))
if i==1:
    a = webbrowser.open('http://google.co.kr')
    print('google browser is open ',a)
elif i==2 :
    b = webbrowser.open("https://python-programs.com")
    print('open a  python-programe ',b)
elif i==3:
    c=webbrowser.open('https://youtube.com')
    print('youtube is open',c)
elif i==4:
    m=webbrowser.open('https://amazon.com')
    print('Amazon is open',m)