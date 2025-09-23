# print("Hello, World!")
# Guide from: 'https://docs.pyscript.net/2025.8.1/beginning-pyscript/'.

import arrr
from pyscript import document                               #  To manage CSS selectors, via DOM.

def translate_english(event):
    #  Get text from HTML element with id = '#english'.
    input_text = document.querySelector('#english')
    english = input_text.value
    #  Set text fo HTML element with id = '#output'.
    output_div = document.querySelector('#output')
    output_div.innerText = arrr.translate(english)
