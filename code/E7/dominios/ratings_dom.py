"""Pairwise 0-7 dissimilarity from an open LLM, for any E7 domain (amendment 2).

Same method as ../llm_ratings.py (expected value over the digits 0-7, prefix KV cache),
with a prompt template per domain. Usage:
  python ratings_dom.py MODEL DOMAIN output.npy [--chat] [--one-order]
DOMAIN ∈ objetos, olores, consonantes, morse (reads data/<dom>_items.json).
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import llm_ratings

SCALE = ("on a scale from 0 to 7, where 0-1 means very similar, 2-3 similar, 4-5 different and 6-7 very different. "
         "Answer with a single digit.\n")
PROMPTS = {
    'objetos': "Rate how different these two things are to a typical person, " + SCALE + "Thing 1: {a}\nThing 2: {b}\nRating:",
    'olores': "Rate how different the smells of these two odorant chemicals are to a typical human nose, " + SCALE +
              "Odorant 1: {a}\nOdorant 2: {b}\nRating:",
    'consonantes': "Two spoken syllables are heard through background noise. Rate how different they sound to a typical "
                   "English listener, " + SCALE + "Syllable 1: {a}\nSyllable 2: {b}\nRating:",
    'morse': "Two Morse code signals are played as beeps (short = 0.05 s, long = 0.15 s, separated by 0.05 s of silence). "
             "Rate how different they sound to a typical listener who does not know Morse code, " + SCALE +
             "Signal 1: {a}\nSignal 2: {b}\nRating:",
}

if __name__ == '__main__':
    model, dom, out = sys.argv[1:4]
    here = os.path.dirname(os.path.abspath(__file__))
    items = [x['text'] for x in json.load(open(f'{here}/data/{dom}_items.json'))]
    tmp = out + '.items.txt'
    open(tmp, 'w').write('\n'.join(items) + '\n')
    llm_ratings.PROMPT = PROMPTS[dom]
    llm_ratings.main(model, tmp, out, chat='--chat' in sys.argv, one_order='--one-order' in sys.argv)
    os.remove(tmp)
