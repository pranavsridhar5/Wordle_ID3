from math import log2
import re
from flask import Flask, render_template, request, redirect, url_for, session
from flask import flash
import random
 
words = []
read_file = open('word_l_2.txt','r')
content = read_file.read()
words = re.findall(r'[a-z]{5}',content)

def out_put(a,b):
    used = [0,0,0,0,0]
    b_used = [0,0,0,0,0]
    res = 0
    for i in range(5):
        if a[i] == b[i]:
            used[i] = 1
            b_used[i] = 1
            res+=2*(3**(4-i))
    for i in range(5):
        if b[i] in a and b_used[i] == 0:
            ind = a.index(b[i])
            if used[ind] != 1:
                used[ind] = 1
                res+=1*(3**(4-i))
    return res

def match(word,pat,words):
    pattern = ''
    pres = []
    not_pres = []
    res = []
    used = [0,0,0,0,0]
    let = ['-','-','-','-','-']
    for i in range(5):
        curr = pat%3
        if curr == 2:
            pattern = f"[{word[4-i]}]"+pattern
            used[4-i] = 1
        elif curr == 1:
            pres.append(word[4-i])
            let[4-i] = word[4-i]
            pattern = '[a-z]'+pattern
        else:
            pattern = '[a-z]'+pattern
            if word[4-i] not in pres and word[4-i] not in not_pres:
                not_pres.append(word[4-i])
        pat = pat//3

    for i in pres:
        if i in not_pres:
            not_pres.pop(not_pres.index(i))
    pattern = re.compile(pattern)
    res = re.findall(pattern,str(words))
    new_res = []
    count = 0
    oth_count = 0
    for i in res:
        new_s = ''
        count = 0
        oth_count = 0
        for n in range(5):
            if used[n] == 0:
                new_s = new_s+i[n]
            if i[n] == let[n]:
                #print(i,let)
                oth_count+=1
        for k in pres:
            if k in new_s:
                count+=1
        for k in not_pres:
            if k in new_s:
                oth_count+=1
        if count == len(pres) and oth_count==0:
            new_res.append(i)

    return new_res

app = Flask(__name__)
app.secret_key = '97531'

def rank_words(candidates):
    """Rank all words by expected information gain (in bits) over the candidate set."""
    pres_words = [0] * 243
    res = []
    n_cand = len(candidates)
    for i in words:
        for n in range(243):
            pres_words[n] = 0
        for k in candidates:
            pres_words[out_put(i, k)] += 1
        tot = 0.0
        if n_cand > 0:
            for count in pres_words:
                if count != 0:
                    p = count / n_cand
                    tot -= p * log2(p)
        res.append([i, tot])
    res.sort(key=lambda x: x[1], reverse=True)
    return res

to_be_guessed = ''
possible_words = words
guesses = []
colours = []

solver_possible_words = words
solver_guesses = []
solver_colours = []

@app.route("/",methods=['GET','POST'])
def main():
    global words,possible_words,to_be_guessed,colours,guesses
    print(to_be_guessed)
    if request.method == 'GET':
        to_be_guessed = random.choice(words)
        possible_words = words
        guesses = []
        colours = []
        res = rank_words(words)
        return render_template('id3_front.html',bestwords = res, mode='play')
    else:
        new_word = request.form['new_word']
        guesses.append(new_word)
        pat = out_put(to_be_guessed,new_word)
        possible_words = match(new_word,pat,possible_words)
        res = rank_words(possible_words)
        colour = []
        for i in range(5):
            col = pat%3
            if col == 2:
                colour.insert(0,'lime')
            elif col == 1:
                colour.insert(0,'gold')
            else:
                colour.insert(0,'silver')
            pat = pat//3
        colours.append(colour)
        random.shuffle(possible_words)
        return render_template('id3_front.html',bestwords = res,posswords = possible_words,guesses = guesses,lent = len(guesses),colours = colours, mode='play')


@app.route("/solver", methods=['GET', 'POST'])
def solver():
    global words, solver_possible_words, solver_guesses, solver_colours
    if request.method == 'GET':
        solver_possible_words = words
        solver_guesses = []
        solver_colours = []
        res = rank_words(words)
        return render_template('id3_front.html', bestwords=res, mode='solver')
    else:
        new_word = request.form['new_word']
        raw_colors = request.form.get('tile_colors', 'silver,silver,silver,silver,silver')
        colour = [c if c in ('silver', 'gold', 'lime') else 'silver' for c in raw_colors.split(',')[:5]]
        while len(colour) < 5:
            colour.append('silver')

        color_to_val = {'silver': 0, 'gold': 1, 'lime': 2}
        pat = sum(color_to_val[c] * (3 ** (4 - i)) for i, c in enumerate(colour))

        solver_guesses.append(new_word)
        solver_colours.append(colour)
        solver_possible_words = match(new_word, pat, solver_possible_words)
        res = rank_words(solver_possible_words)
        return render_template(
            'id3_front.html',
            bestwords=res,
            posswords=solver_possible_words,
            guesses=solver_guesses,
            lent=len(solver_guesses),
            colours=solver_colours,
            mode='solver',
        )

    
if __name__ == '__main__':
    app.run(debug=True)
