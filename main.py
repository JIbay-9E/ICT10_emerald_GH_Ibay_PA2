# if elif statments
from pyscript import display, document


def students_classification(e):
    document.getElementById('result').innerHTML = ' '

    classification = float(document.getElementById('number1').value)

    if classification >100:
        display(f'really now?', target="result")
    elif classification >= 95:
        display(f'bergamo 1', target="result")
    elif classification >= 91:
        display(f'bergamo 2', target="result")
    elif classification >= 86:
        display(f'bergamo 3', target="result")
    elif classification >= 75:
        display(f'perugia 1', target="result")
    elif classification >= 65:
        display(f'perugia2', target="result")
    else:
        display(f'failed', target="result")
    


