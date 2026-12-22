"""Service icons, drawn like pen on paper: thick and thin lines, corners that overshoot, a flat colour that misses the line a little.
Each drawing is a list of pen strokes on a 48 x 48 sheet. "~" is a curve through the points, "-" a straight line, "#" the colour patch."""
import math, random

DRAWINGS = dict(
 # a notebook with ticked jobs and a pencil: the tool built around how you work
 software=['#28,34 39,19 43,22 32,38 27,41', '-10,7 9,41', '-9,8 33,7', '-33,6 33,19', '-9,41 25,41', '~6,14 9,12 12,14', '~6,24 9,22 12,24', '~6,34 9,32 12,34',
           '~15,16 17,19 22,12', '-25,16 30,15', '~15,26 17,29 22,22', '-15,35 22,35', '-38,18 27,34', '-43,22 32,38', '~38,18 41,18 43,22', '-27,34 26,41', '-26,41 32,38'],
 # a shop with an awning and a mouse arrow at the door: your shop, open online
 web=['#10,8 38,8 43,19 36,23 31,20 24,23 17,20 11,23 5,19', '-10,8 38,7', '-10,7 5,19', '-38,7 43,19', '~5,19 8,24 12,23 14,19', '~14,19 18,24 21,23 24,19', '~24,19 28,24 31,23 33,19', '~33,19 37,24 41,23 43,18',
      '-9,24 9,41', '-39,24 39,31', '-6,41 26,41', '-14,28 14,35', '-13,28 23,28', '-23,28 23,35', '-14,35 24,35', '-29,28 30,43', '-29,28 41,37', '-30,43 34,38', '-34,38 41,37'],
 # a question and the answer under it
 ai=['#21,24 41,23 44,29 43,37 37,40 22,39 19,32', '~18,6 8,8 4,16 8,25 12,27 10,33 18,28', '~18,6 29,6 35,12 34,19', '-11,14 27,13', '-11,20 19,20',
     '~18,28 20,23 28,22 38,23 44,28 43,36 38,40', '~38,40 41,45 32,41 23,40 18,35 18,28', '~26,32 29,35 36,28'],
 # a seedling in a pot: a first version that keeps growing
 saas=['#25,20 28,12 38,9 37,17 31,21', '-12,28 36,28', '-13,28 13,32', '-35,28 35,32', '-12,32 36,32', '-15,32 18,43', '-33,32 30,43', '-17,43 31,43', '~24,28 23,21 25,14',
       '~24,20 27,12 38,9 37,17 31,21 24,20', '~26,18 30,15 34,13', '~24,24 20,17 10,14 12,21 18,25 24,24', '~21,22 17,19 14,17'],
 # a shopping bag with bread sticking out
 shop=['#10,18 38,18 40,42 8,42', '-10,18 8,42', '-9,18 39,17', '-38,17 40,42', '-8,42 41,41', '~17,25 17,30 24,33 31,30 31,24', '~20,17 22,8 27,4 31,7 29,17', '-24,12 28,14', '-25,8 29,10', '~12,17 11,12 14,9 17,12 17,17', '~14,9 13,6 15,4'],
 # a magnifying glass that finds the pin on the map
 seen=['#20,27 14,19 16,13 20,11 25,13 26,19', '~20,5 9,9 5,19 9,29 20,33', '~20,33 30,29 34,19 30,9 19,5', '-30,28 41,40', '-28,31 38,43', '~41,40 42,43 38,43', '~20,27 14,20 15,13 20,11 25,13 26,20 20,27', '~19,17 21,17 20,19 19,17'])

def _ink(pts, curve, rnd):
    """One stroke as a filled shape: it wavers slowly, swells in the middle and thins where the pen lifts."""
    if curve:  # smooth line through the points
        q = [pts[0], *pts, pts[-1]]; line = []
        for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
            line += [tuple(.5 * (2 * b[i] + (c[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * c[i] - d[i]) * t * t + (3 * b[i] - a[i] - 3 * c[i] + d[i]) * t ** 3) for i in (0, 1)) for t in (0, .25, .5, .75)]
        line.append(pts[-1])
    else:
        (x, y), (u, v) = pts; n = max(3, round(math.hypot(u - x, v - y) / 5)); line = [(x + (u - x) * i / n, y + (v - y) * i / n) for i in range(n + 1)]
    p1, p2, amp, base = rnd.uniform(0, 6.3), rnd.uniform(0, 6.3), .34, rnd.uniform(.88, 1.12); left, right = [], []
    for i, (x, y) in enumerate(line):
        (a, b), (c, d) = line[max(0, i - 1)], line[min(len(line) - 1, i + 1)]; l = math.hypot(c - a, d - b) or 1; nx, ny = -(d - b) / l, (c - a) / l
        t = i / (len(line) - 1); off = amp * math.sin(p1 + t * 5) + amp * .5 * math.sin(p2 + t * 11); w = base * (.62 + .5 * math.sin(math.pi * min(1, t * 1.15 + .08)))
        left.append((x + nx * (off + w), y + ny * (off + w))); right.append((x + nx * (off - w), y + ny * (off - w)))
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in left + right[::-1]) + 'Z'

def _draw(name, strokes):
    rnd = random.Random(name); fill = ink = ''  # the same wobble on every build
    for s in strokes:
        pts = [tuple(map(float, p.split(','))) for p in s[1:].split()]
        if s[0] == '#': fill += 'M' + 'L'.join(f'{x + 1.3:.1f} {y + 1.1:.1f}' for x, y in pts) + 'Z'
        else: ink += _ink(pts, s[0] == '~', rnd)
    return f'<path d="{fill}" opacity=".3"/><path d="{ink}"/>'

ICONS = {k: _draw(k, v) for k, v in DRAWINGS.items()}
