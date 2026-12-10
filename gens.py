"""No-AI generators: Maths + Reasoning. Answer, formula aur short tricks code se bante hain (isliye hamesha sahi)."""
import random
from fractions import Fraction
R, C, A = random.randint, random.choice, "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def _o(a):
    s = max(1, round(abs(a) * C([.05, .1, .15])))
    return random.sample([a + s * k for k in range(-4, 5) if k and a + s * k and (a + s * k > 0) == (a > 0)], 3)

def num(q, a, sol, f="", t=(), fmt="{}"):
    o = _o(a) + [a]; random.shuffle(o)
    return dict(q=q, options=[fmt.format(x) for x in o], answer="ABCD"[o.index(a)], solution=sol, formula=f, tricks=list(t))

def txt(q, a, wrong, sol, f="", t=()):
    o = list(dict.fromkeys(x for x in wrong if x != a))[:3] + [a]; random.shuffle(o)
    return dict(q=q, options=o, answer="ABCD"[o.index(a)], solution=sol, formula=f, tricks=list(t))

def pair():  # a, b jinka a*b/(a+b) integer ho
    for _ in range(300):
        a, b = R(4, 60), R(4, 60)
        if a != b and a * b % (a + b) == 0: return a, b
    return 12, 24

# ---------------- MATHS ----------------
def pct():
    t = R(1, 3)
    if t == 1:
        p, n = C([5, 10, 15, 20, 25, 30, 40, 45, 60, 75]), R(2, 60) * 20; a = n * p // 100
        return num(f"What is {p}% of {n}?", a, f"{p}% of {n} = {p}/100 × {n} = {a}", "x% of y = x × y / 100",
                   ["Start from 10% (shift the decimal), build others: 5% = half, 15% = 10% + 5%", f"Swap: {p}% of {n} = {n}% of {p}"])
    if t == 2:
        p, n = C([10, 20, 25, 30, 40, 50]), R(2, 60) * 20; x = n * (100 + p) // 100
        return num(f"A number increased by {p}% becomes {x}. Find the number.", n, f"N × {100 + p}/100 = {x} → N = {x} × 100/{100 + p} = {n}",
                   "New = Old × (100 + x)/100", [f"{p}% = {Fraction(p, 100)}: multiply by {Fraction(100 + p, 100)}; divide to go back"])
    a, b = C([10, 20, 30, 40, 50]), C([10, 20, 30, 40, 50]); net = a - b - a * b // 100
    return num(f"A price is increased by {a}% and then decreased by {b}%. Net change in % (+ increase, − decrease)?", net,
               f"Net = {a} − {b} − ({a}×{b})/100 = {net}%", "Net % = x + y + xy/100 (decrease as −y)", ["Never add/subtract successive % directly; use x + y + xy/100"], "{}%")

def ratio():
    a, b = R(1, 9), R(1, 9); b += a == b; k = R(2, 30); T = (a + b) * k; w = C(["larger", "smaller"])
    ans = (max if w == "larger" else min)(a, b) * k
    return num(f"₹{T} is divided between A and B in the ratio {a}:{b}. Find the {w} share.", ans, f"Total parts = {a + b}; 1 part = {T}/{a + b} = {k}; share = {ans // k} × {k} = ₹{ans}",
               "Share = (ratio part / sum of parts) × Total", [f"1 part = Total ÷ {a + b} = {k}, then multiply"], "₹{}")

def avg():
    if R(0, 1):
        n, a, d = R(4, 9), R(30, 60), R(-2, 6); b = a + d; x = b * (n + 1) - a * n
        return num(f"The average of {n} numbers is {a}. When a new number {x} is included, the new average is?", b, f"Sum = {n}×{a} = {a * n}; new sum = {a * n + x}; ÷ {n + 1} = {b}",
                   "Average = Sum / Count", ["New avg = old avg + (new no. − old avg)/(n+1)"])
    n = R(5, 60); k = C(["odd", "even"]); ans = n if k == "odd" else n + 1
    return num(f"What is the average of the first {n} {k} natural numbers?", ans, f"Average of first n {k} numbers = {'n' if k == 'odd' else 'n + 1'} = {ans}",
               "Avg of first n odd = n; first n even = n + 1; first n natural = (n+1)/2", ["Memorise: odd → n, even → n+1"])

def pl():
    t = R(1, 3)
    if t == 1:
        cp, p = R(2, 80) * 20, C([5, 10, 15, 20, 25, 30, 40, 50]); sp = cp * (100 + p) // 100
        return num(f"An article bought for ₹{cp} is sold at {p}% profit. Find the selling price.", sp, f"SP = {cp} × {100 + p}/100 = ₹{sp}", "SP = CP × (100 + P%)/100", [f"Profit = {p}% of {cp}; add it to CP"], "₹{}")
    if t == 2:
        cp, p = R(2, 80) * 20, C([5, 10, 15, 20, 25, 30, 40, 50]); sp = cp * (100 - p) // 100
        return num(f"An article is sold for ₹{sp} at a loss of {p}%. Find the cost price.", cp, f"CP = {sp} × 100/{100 - p} = ₹{cp}", "CP = SP × 100/(100 − L%)", ["Divide SP by the fraction (100 − L)/100"], "₹{}")
    m, d = R(2, 80) * 20, C([5, 10, 15, 20, 25, 30, 40, 50]); sp = m * (100 - d) // 100
    return num(f"The marked price is ₹{m}. After a discount of {d}%, what is the selling price?", sp, f"SP = {m} × {100 - d}/100 = ₹{sp}", "SP = MP × (100 − D%)/100", [f"Pay only {100 - d}% of marked price"], "₹{}")

def si():
    P, r, t = R(1, 50) * 100, R(2, 15), R(1, 6); I = P * r * t // 100
    if R(0, 1): return num(f"Find the simple interest on ₹{P} at {r}% per annum for {t} years.", I, f"SI = {P}×{r}×{t}/100 = ₹{I}", "SI = P × R × T / 100", [f"P/100 = {P // 100}; then × {r} × {t}"], "₹{}")
    return num(f"What is the amount on ₹{P} at {r}% simple interest per annum after {t} years?", P + I, f"SI = {P}×{r}×{t}/100 = {I}; Amount = {P} + {I} = ₹{P + I}", "A = P + SI = P(1 + RT/100)", ["Amount = P × (100 + RT)/100"], "₹{}")

def ci():
    P, r = R(1, 40) * 100, C([10, 20]); A2 = P * (100 + r) ** 2 // 10000
    if R(0, 1): return num(f"Find the compound interest on ₹{P} at {r}% per annum for 2 years.", A2 - P, f"A = {P}×({100 + r}/100)² = {A2}; CI = {A2} − {P} = ₹{A2 - P}", "A = P(1 + R/100)ⁿ; CI = A − P", [f"2-yr effective rate = R + R²/100 = {r + r * r // 100}%"], "₹{}")
    return num(f"What is the amount on ₹{P} at {r}% compound interest per annum after 2 years?", A2, f"A = {P}×({100 + r}/100)² = ₹{A2}", "A = P(1 + R/100)ⁿ", [f"Multiply by {Fraction(100 + r, 100)} twice"], "₹{}")

def tw():
    a, b = pair(); t = a * b // (a + b)
    if R(0, 1): return num(f"A can finish a work in {a} days and B in {b} days. Working together, in how many days?", t, f"1/{a} + 1/{b} = {a + b}/{a * b} → {a * b}/{a + b} = {t} days", "Together = ab/(a + b)", ["Take LCM as total work, add efficiencies"])
    return num(f"A and B together finish a work in {t} days; A alone takes {a} days. How many days will B alone take?", b, f"1/B = 1/{t} − 1/{a} → B = {b} days", "B = (A × T)/(A − T)", ["Total work = LCM; B's efficiency = together − A's"])

def td():
    t = R(1, 3)
    if t == 1:
        k = R(1, 9); return num(f"Convert {18 * k} km/h into m/s.", 5 * k, f"{18 * k} × 5/18 = {5 * k} m/s", "km/h → m/s: × 5/18", ["18 km/h = 5 m/s; scale it"], "{} m/s")
    if t == 2:
        k, s = R(1, 9), R(5, 30); return num(f"A train running at {18 * k} km/h crosses a pole in {s} seconds. Find its length (m).", 5 * k * s, f"Speed = {5 * k} m/s; Length = {5 * k} × {s} = {5 * k * s} m", "Length = Speed × Time", ["Convert speed to m/s first"], "{} m")
    for _ in range(300):
        x, y = R(10, 80), R(10, 80)
        if x != y and 2 * x * y % (x + y) == 0: break
    else: x, y = 40, 60
    return num(f"A man covers a distance at {x} km/h and returns at {y} km/h. Find his average speed (km/h).", 2 * x * y // (x + y), f"2xy/(x+y) = 2×{x}×{y}/{x + y} = {2 * x * y // (x + y)}", "Avg speed (equal distance) = 2xy/(x + y)", ["Never take the simple average of speeds"], "{} km/h")

def alg():
    t = R(1, 3)
    if t == 1:
        x, a, b = R(2, 20), R(2, 9), R(1, 30); return num(f"If {a}x + {b} = {a * x + b}, find x.", x, f"{a}x = {a * x + b} − {b} = {a * x}; x = {x}", "ax + b = c → x = (c − b)/a", ["Back-solve using options"])
    if t == 2:
        x, y = R(2, 12), R(2, 12); return num(f"If x + y = {x + y} and xy = {x * y}, find x² + y².", x * x + y * y, f"x² + y² = (x+y)² − 2xy = {(x + y) ** 2} − {2 * x * y} = {x * x + y * y}", "x² + y² = (x + y)² − 2xy", ["Don't solve for x and y, use identity"])
    m, n = R(2, 20), R(2, 20); return num(f"Find the value of ({m} + {n})² − ({m} − {n})².", 4 * m * n, f"(a+b)² − (a−b)² = 4ab = 4×{m}×{n} = {4 * m * n}", "(a+b)² − (a−b)² = 4ab", ["Direct: 4 × a × b"])

def mens():
    t, k = R(1, 4), R(1, 5)
    if t == 1: return num(f"Find the area of a circle of radius {7 * k} cm (π = 22/7).", 154 * k * k, f"πr² = 22/7 × {7 * k}² = {154 * k * k} cm²", "Area = πr²", ["Take r as a multiple of 7 → 7 cancels"], "{} cm²")
    if t == 2:
        h = R(2, 20); return num(f"Find the volume of a cylinder with radius {7 * k} cm and height {h} cm (π = 22/7).", 154 * k * k * h, f"πr²h = 22/7 × {7 * k}² × {h} = {154 * k * k * h} cm³", "V = πr²h", ["Cancel 7 first, then multiply"], "{} cm³")
    if t == 3:
        a = R(2, 12); return num(f"The volume of a cube is {a ** 3} cm³. Find its total surface area.", 6 * a * a, f"a = ∛{a ** 3} = {a}; TSA = 6a² = {6 * a * a}", "TSA = 6a²; V = a³", ["Memorise cubes up to 15³"], "{} cm²")
    return num(f"A rectangle has length {3 * k} m and breadth {4 * k} m. Find its diagonal.", 5 * k, f"√({3 * k}² + {4 * k}²) = {5 * k} m", "d = √(l² + b²)", ["Pythagorean triples: 3-4-5, 5-12-13, 8-15-17"], "{} m")

def stats():
    if R(0, 1):
        n = C([5, 7, 9]); L = random.sample(range(5, 60), n); return num(f"Find the median of: {', '.join(map(str, L))}.", sorted(L)[n // 2], f"Sorted: {sorted(L)}; middle term = {sorted(L)[n // 2]}", "Median (odd n) = ((n+1)/2)th term", ["Sort first, then pick the centre"])
    r, b = R(2, 9), R(2, 9); p = Fraction(r, r + b); f = lambda x: f"{x.numerator}/{x.denominator}"
    return txt(f"A bag has {r} red and {b} blue balls. One ball is drawn at random. Probability that it is red?", f(p), [f(Fraction(b, r + b)), f(Fraction(r, b)), f(Fraction(r + 1, r + b)), f(Fraction(1, r + b))],
               f"P = favourable/total = {r}/{r + b} = {f(p)}", "P(E) = favourable / total outcomes", ["Total = sum of all balls (denominator)"])

def simp():
    if R(0, 1):
        a, b, c, e = R(5, 50), R(2, 12), R(2, 12), R(2, 9); d = e * R(2, 12); return num(f"Simplify: {a} + {b} × {c} − {d} ÷ {e}", a + b * c - d // e, f"BODMAS: {b}×{c} = {b * c}; {d}÷{e} = {d // e}; {a} + {b * c} − {d // e} = {a + b * c - d // e}", "BODMAS: Brackets, Of, Division, Multiplication, Addition, Subtraction", ["Do ÷ and × first, then + and −"])
    a, b = R(30, 99), R(2, 29); return num(f"Find the value of {a}² − {b}².", a * a - b * b, f"({a}−{b})({a}+{b}) = {a - b} × {a + b} = {a * a - b * b}", "a² − b² = (a − b)(a + b)", ["Never square big numbers; use the identity"])

def nsys():
    t = R(1, 3)
    if t == 1: n = R(10, 60); return num(f"Find the sum of the first {n} natural numbers.", n * (n + 1) // 2, f"n(n+1)/2 = {n}×{n + 1}/2 = {n * (n + 1) // 2}", "Σn = n(n+1)/2; Σn² = n(n+1)(2n+1)/6", ["Pair up: first + last = n + 1"])
    if t == 2:
        d = C([7, 9, 11, 13, 12, 15])
        while True:
            N = R(100, 999)
            if N % d: break
        return num(f"What is the smallest number to be added to {N} so that it becomes divisible by {d}?", d - N % d, f"{N} ÷ {d} leaves remainder {N % d}; add {d} − {N % d} = {d - N % d}", "Add (divisor − remainder)", ["Find remainder only; ignore the quotient"])
    N, m = R(50, 500), R(3, 12); return num(f"How many multiples of {m} are there from 1 to {N}?", N // m, f"⌊{N}/{m}⌋ = {N // m}", "Count = ⌊N/m⌋", ["Integer part of N ÷ m"])

def hcf():
    g = R(2, 15); m, n = C([(2, 3), (3, 4), (3, 5), (2, 5), (4, 5), (5, 6), (3, 7), (2, 7), (4, 7), (5, 7)]); a, b, t = g * m, g * n, R(1, 3)
    if t == 1: return num(f"Find the HCF of {a} and {b}.", g, f"{a} = {g}×{m}, {b} = {g}×{n} (co-prime {m}, {n}) → HCF = {g}", "HCF × LCM = product of two numbers", ["HCF = difference-based: gcd(a, b) = gcd(a, b − a)"])
    if t == 2: return num(f"Find the LCM of {a} and {b}.", g * m * n, f"LCM = {g} × {m} × {n} = {g * m * n}", "LCM = a × b / HCF", ["Divide by HCF first, then multiply"])
    return num(f"The HCF of two numbers is {g} and their LCM is {g * m * n}. If one number is {a}, find the other.", b, f"Other = HCF × LCM / {a} = {g}×{g * m * n}/{a} = {b}", "HCF × LCM = N₁ × N₂", ["Product of numbers = product of HCF and LCM"])

# ---------------- REASONING ----------------
def nseries():
    t = R(1, 4)
    if t == 1: a, d = R(1, 40), R(2, 15); s, h, f = [a + d * i for i in range(6)], f"Add {d} each time", "Arithmetic progression: next = last + d"
    elif t == 2: a, r = R(1, 5), R(2, 4); s, h, f = [a * r ** i for i in range(6)], f"Multiply by {r} each time", "Geometric series: next = last × r"
    elif t == 3: n, k = R(1, 8), R(0, 9); s, h, f = [(n + i) ** 2 + k for i in range(6)], f"Squares of {n}, {n + 1}, … plus {k}", "Check n², n³, n² ± k"
    else:
        a, d, e = R(1, 20), R(1, 5), R(1, 4); s = [a]
        for i in range(5): s.append(s[-1] + d + e * i)
        h, f = "Differences themselves form an AP", "Take 1st and 2nd differences"
    return num(f"Find the next term: {', '.join(map(str, s[:5]))}, ?", s[5], f"{h} → next term = {s[5]}", f, ["Write the differences below the series", "If differences grow fast, test ×, squares, cubes"])

def aseries():
    if R(0, 1):
        st_, k = R(0, 10), R(1, 4); i = [(st_ + k * j) % 26 for j in range(5)]; a = A[i[4]]
        return txt(f"Find the next letter: {', '.join(A[x] for x in i[:4])}, ?", a, [A[(i[4] + d) % 26] for d in (1, -1, 2, -2)], f"Position gap = +{k} each time → {a}", "A=1 … Z=26", ["Write positions (A=1…Z=26) and look at the gap"])
    p = R(2, 25); return num(f"If the letter {A[p - 1]} is at position {p} from the left of the alphabet, its position from the right is?", 27 - p, f"Right = 27 − {p} = {27 - p}", "Left position + Right position = 27", ["Remember 27, not 26"])

def coding():
    W = ["CAT", "DOG", "BOOK", "PEN", "FISH", "LION", "TREE", "MILK", "STAR", "ROAD", "BIRD", "WORK", "TIME", "NOTE", "LAMP"]
    enc = lambda w, s: "".join(A[(A.index(c) + s) % 26] for c in w)
    if R(0, 1):
        s, (w1, w2) = R(1, 5), random.sample(W, 2)
        return txt(f"In a certain code, {w1} is written as {enc(w1, s)}. How is {w2} written in that code?", enc(w2, s), [enc(w2, s + 1), enc(w2, s - 1), enc(w2, s + 2), enc(w2, -s)], f"Each letter is shifted +{s} → {w2} = {enc(w2, s)}", "Compare first letters to find the shift", ["Find the shift from the first letter only, then apply"])
    w = C(W); v = sum(A.index(c) + 1 for c in w)
    return num(f"If A = 1, B = 2, … Z = 26, what is the sum of the letter values of the word {w}?", v, " + ".join(str(A.index(c) + 1) for c in w) + f" = {v}", "A=1, B=2 … Z=26", ["Remember: E=5, J=10, O=15, T=20, Y=25 as anchors"])

def rank():
    n = R(15, 60); p = R(3, n - 3); q = n - p + 1; who, w2 = C([("Ravi", "persons"), ("Meena", "students")])
    return num(f"In a row, {who} is {p}th from the left and {q}th from the right. How many {w2} are in the row?", n, f"Total = {p} + {q} − 1 = {n}", "Total = (Left rank + Right rank) − 1", ["Add both ranks, subtract 1 (counted twice)"])

def direction():
    if R(0, 1):
        k = R(1, 8); d1 = 3 * k + R(1, 6)
        return num(f"A man walks {d1} km north, turns right and walks {4 * k} km, then turns right and walks {d1 - 3 * k} km. How far is he from the start (km)?", 5 * k, f"North net = {d1} − {d1 - 3 * k} = {3 * k}; East = {4 * k}; distance = √({3 * k}² + {4 * k}²) = {5 * k}", "d = √(x² + y²)", ["Cancel opposite legs first; use 3-4-5 / 5-12-13 triples"], "{} km")
    D = ["North", "East", "South", "West"]; mv = [C([("right", 1), ("left", -1), ("about turn", 2)]) for _ in range(3)]; i = 0
    for _, v in mv: i = (i + v) % 4
    return txt(f"Rohan is facing North. He turns {mv[0][0]}, then {mv[1][0]}, then {mv[2][0]}. Which direction is he facing now?", D[i], [x for x in D if x != D[i]], "Right = +90°, left = −90°, about turn = 180° (clockwise from North)", "N→E→S→W is clockwise", ["Right = step forward in N-E-S-W, left = step back"])

def arith():
    c, h = R(3, 25), R(3, 25)
    return num(f"In a farm, the total number of heads of cows and hens is {c + h} and the total number of legs is {4 * c + 2 * h}. Find the number of cows.", c, f"Cows = (legs − 2×heads)/2 = ({4 * c + 2 * h} − {2 * (c + h)})/2 = {c}", "Cows = (Legs − 2 × Heads)/2", ["Assume all are hens, extra legs ÷ 2 = cows"])

def age():
    if R(0, 1):
        for _ in range(500):
            s, m, k = R(3, 20), R(3, 6), R(2, 5)
            if k < m and (s * (m - k)) % (k - 1) == 0 and 1 <= s * (m - k) // (k - 1) <= 20: break
        else: s, m, k = 10, 4, 2
        n = s * (m - k) // (k - 1)
        return num(f"A father is {m} times as old as his son. After {n} years he will be {k} times as old. Find the son's present age.", s, f"{m}s + {n} = {k}(s + {n}) → s = {s}", "Father = m×son; F + n = k(S + n)", ["Age difference never changes: use it"])
    a, b, k, n = R(2, 7), R(2, 7), R(2, 9), R(2, 10); a += a == b
    return num(f"The present ages of A and B are in the ratio {a}:{b} and their sum is {(a + b) * k} years. What will be A's age after {n} years?", a * k + n, f"1 part = {k}; A = {a * k}; after {n} yrs = {a * k + n}", "Part = Sum/(a + b)", ["Find 1 part first"])

def analogy():
    n, m = R(2, 12), R(2, 12); n += n == m
    rule, f = C([("n²", lambda x: x * x), ("n³", lambda x: x ** 3), ("n² + n", lambda x: x * x + x), ("n² − 1", lambda x: x * x - 1)])
    return num(f"{n} : {f(n)} :: {m} : ?", f(m), f"Rule: {rule} → {m} gives {f(m)}", "Try n², n³, n(n+1), n² ± 1", ["Test the first pair against squares and cubes"])

def mirror():
    h, m = R(1, 11), C(range(0, 60, 5)); x = 720 - (h * 60 + m); fm = lambda v: f"{(v % 720) // 60 or 12}:{v % 60:02d}"
    return txt(f"What is the mirror image of the time {h}:{m:02d} on a clock?", fm(x), [fm(x + 5), fm(x - 5), fm(x + 10), fm(x - 60)], f"11:60 − {h}:{m:02d} = {fm(x)}", "Mirror time = 11:60 − given time", ["Subtract from 11:60 (use 12:00 if 12 o'clock is crossed)"])

def cubes():
    if R(1, 8) == 1:
        x = R(1, 6); return num(f"On a standard die, the face opposite to {x} shows?", 7 - x, f"Opposite faces add to 7 → 7 − {x} = {7 - x}", "Opposite faces sum = 7", ["1-6, 2-5, 3-4"])
    n, c = R(3, 12), C([3, 2, 1, 0]); ans = {3: 8, 2: 12 * (n - 2), 1: 6 * (n - 2) ** 2, 0: (n - 2) ** 3}[c]
    return num(f"A cube of side {n} cm is painted on all faces and cut into 1 cm cubes. How many small cubes have exactly {c} painted faces?", ans, f"Exactly {c} faces → {ans}", "3 faces: 8 | 2 faces: 12(n−2) | 1 face: 6(n−2)² | 0 face: (n−2)³", ["Corners 8, edges 12(n−2), faces 6(n−2)², inside (n−2)³"])

GEN = {"Percentage": pct, "Ratio & Proportion": ratio, "Average": avg, "Profit & Loss": pl, "Simple Interest": si, "Compound Interest": ci,
       "Time & Work": tw, "Time & Distance": td, "Algebra": alg, "Mensuration 2D & 3D": mens, "Statistics & Probability": stats,
       "Simplification": simp, "Number System": nsys, "HCF–LCM": hcf, "Number Series": nseries, "Alphabet Series": aseries,
       "Coding-Decoding": coding, "Number Ranking": rank, "Direction Sense": direction, "Arithmetic Reasoning": arith,
       "Age Problems": age, "Analogy": analogy, "Mirror Images": mirror, "Cubes & Dice": cubes}
has = lambda t: t in GEN

def make(topic, n=60):
    out = []
    for _ in range(n):
        try: out.append(GEN[topic]())
        except Exception: pass
    return out
