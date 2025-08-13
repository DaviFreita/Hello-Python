status = True

if(status==True):
    notaOne = int(input('Digite a primeira nota:'))
    notaTwo = int(input('Digite a segunda nota:'))
    notaThree = int(input('Digite a terceira nota:'))
    media = (notaOne + notaTwo + notaThree) / 3
    if media >= 7.0 :
        print('Aprovado')
        print('Media final: {:.1f}'.format(media))
    elif media >= 5.0:
        print('Prova final')
        print('Media final: {:.1f}'.format(media))
    else :
        print('Reprovado')
        print('Media final: {:.1f}'.format(media))
else:
    print('Aluno inativo')
