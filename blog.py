from flask import Flask, render_template, request

app = Flask(__name__)

def win_xp_for_level(level):
    if level <=1999:
        return level//13
    if 1999 < level <= 2500:
        return level//10
    elif 2500 < level <= 2799:
        return level//8
    elif 2799 < level <= 2999:
        return level//6
    elif 2999 < level <= 3099:
        return level//4
    elif 3099 < level <= 3999:
        return level//2
    else:
        return level//1

def lose_xp_for_level(level):
    if level <=49:
        return level - level
    if 49 < level <= 299:
        return level//1
    elif 299 < level <= 599:
        return level//2
    elif 599 < level <= 799:
        return level//3
    elif 799 < level <= 999:
        return level//4
    elif 999 < level <= 1099:
        return level//5
    elif 1099 < level <= 1199:
        return level//6
    elif 1199 < level <= 1299:
        return level//7
    elif 1299 < level <= 1499:
        return level//8
    elif 1499 < level <= 1799:
        return level//9
    elif 1799 < level <= 3999:
        return level//10
    else:
        return level//15


@app.route("/", methods = ['GET', 'POST' ])
def calc():
    current_level = None
    purpose = None
    win = None
    lose = None
    result = None
    error = None

    if request. method == 'POST':
        current_level = request.form.get('current_level', type=int)
        purpose = request.form.get('purpose', type=int)
        if current_level is None or purpose is None:
            error = "Введите оба уровня"
        elif current_level < 0 or purpose < 0:
            error = "Уровень не может быть отрицательным"
        elif purpose < current_level:
            error = "Желаемый уровень не должен быть меньше нынешнего!"
        else:
            win = win_xp_for_level(purpose-current_level)
            lose = lose_xp_for_level(purpose-current_level)
            result = purpose - current_level

    return render_template(
    'calc.html',
    current_level=current_level,
    purpose=purpose,
    win=win,
    lose=lose,
    result=result,
    error=error)

if __name__ == '__main__':
    app.run(debug=True)