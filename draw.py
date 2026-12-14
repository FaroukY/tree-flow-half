#!/usr/bin/env python3
"""Generate the figures for Tree-flow.tex using only Python, Ipe and LaTeX.

    python3 draw.py            # write .ipe drawings and export vector PDFs
    python3 draw.py --export   # preserve edits in the .ipe files
    python3 draw.py --ipe      # just regenerate Ipe files, without exporting

Each mathematical label is an editable LaTeX text object. Coordinates below
are in PostScript points with the origin at the lower left. Named layers keep
the tree, highlighted paths, and labels individually editable in Ipe.
"""

import argparse
import os
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "figures"
COLORS = {
    "ink": "0.095 0.125 0.165",
    "tree": "0.36 0.40 0.46",
    "bluepath": "0.055 0.275 0.55",
    "localpath": "0.65 0.205 0.035",
    "greenpath": "0.00 0.39 0.30",
    "redentry": "0.68 0.09 0.10",
    "subtree": "0.885 0.933 0.970",
    "pale": "0.80 0.83 0.86",
}
BLUE, RUST, GREEN, RED = "bluepath", "localpath", "greenpath", "redentry"


def fmt(*numbers):
    return " ".join(f"{v:.3f}".rstrip("0").rstrip(".") for v in numbers)


class Ipe:
    def __init__(self, width, height):
        self.doc = ET.Element("ipe", version="70218", creator="draw.py")
        ET.SubElement(self.doc, "info", tex="pdftex")
        ET.SubElement(self.doc, "preamble").text = (
            r"\input{glyphtounicode}\pdfgentounicode=1 "
            r"\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath,amssymb}"
        )
        style = ET.SubElement(self.doc, "ipestyle", name="tree-flow")
        size = fmt(width, height)
        ET.SubElement(style, "layout", paper=size, origin="0 0", frame=size, crop="no")
        for key, rgb in COLORS.items():
            ET.SubElement(style, "color", name=key, value=rgb)
        self.page = ET.SubElement(self.doc, "page")
        layers = ["tree", "paths", "nodes", "labels"]
        for name in layers:
            ET.SubElement(self.page, "layer", name=name)
        ET.SubElement(self.page, "view", layers=" ".join(layers), active="labels")

    def line(self, pts, color="tree", weight=1.1, dash=None, layer="paths"):
        attr = {
            "layer": layer,
            "stroke": color,
            "pen": fmt(weight),
            "cap": "1",
            "join": "1",
        }
        if dash:
            attr["dash"] = dash
        ET.SubElement(self.page, "path", **attr).text = (
            "\n".join(fmt(*p) + (" l" if i else " m") for i, p in enumerate(pts)) + "\n"
        )

    def box(self, x1, y1, x2, y2, color="subtree"):
        ET.SubElement(self.page, "path", layer="tree", fill=color).text = (
            fmt(x1,y1) + " m\n" + fmt(x2,y1) + " l\n" + fmt(x2,y2)
            + " l\n" + fmt(x1,y2) + " l\nh\n"
        )

    def circle(self, x, y, r=2.25, color="ink", layer="nodes"):
        ET.SubElement(self.page, "path", layer=layer, fill=color).text = (
            fmt(r, 0, 0, r, x, y) + " e\n"
        )

    def ring(self, x, y, r=6, color=RED):
        ET.SubElement(
            self.page, "path", layer="paths", stroke=color, pen="1.15"
        ).text = fmt(r, 0, 0, r, x, y) + " e\n"

    def label(self, x, y, tex, color="ink", size=11, align="center"):
        t = ET.SubElement(
            self.page,
            "text",
            layer="labels",
            type="label",
            pos=fmt(x, y),
            stroke=color,
            halign=align,
            valign="center",
            size="normal",
            transformations="translations",
        )
        t.text = rf"\fontsize{{{fmt(size)}}}{{{fmt(size + 2)}}}\selectfont " + tex

    def save(self, name):
        ET.indent(self.doc)
        body = ET.tostring(self.doc, encoding="unicode")
        (OUT / (name + ".ipe")).write_text(
            '<?xml version="1.0"?>\n<!DOCTYPE ipe SYSTEM "ipe.dtd">\n' + body + "\n",
            encoding="utf-8",
        )


def private():
    """The same two capacity-one edges are used for all copies of i."""
    d = Ipe(326, 58)
    y = 29
    xs = [18, 97, 229, 308]
    d.line([(xs[0], y), (xs[1], y)], "ink", 1.65)
    d.line([(xs[1], y), (117, y)], layer="tree")
    d.line([(117, y), (209, y)], dash="[1.2 3.5] 0", layer="tree")
    d.line([(209, y), (xs[2], y)], layer="tree")
    d.line([(xs[2], y), (xs[3], y)], "ink", 1.65)
    for x, label in zip(xs, ["$s_i'$", "$s_i$", "$t_i$", "$t_i'$"]):
        d.circle(x, y, 2.45)
        d.label(x, y+16, label, size=12)
    for mid in (57, 269):
        d.label(mid, 12, "capacity $1$", size=10.5)
    d.label(163, 12, "original path $P_i$", size=10.5)
    return d


def star():
    """The blue and orange paths each prevent one choice."""
    d = Ipe(260, 97)
    left, v, right, a, b = (17, 41), (130, 41), (243, 41), (86, 87), (174, 87)
    d.line([left, v, right], "ink", 1.2, layer="tree")
    d.line([a, v, b], "ink", 1.2, layer="tree")
    d.line([(17, 47), (116, 47), (82, 83)], BLUE, 2.2)
    d.line([(243, 47), (144, 47), (178, 83)], RUST, 2.2)
    for p in (left,v,right,a,b):
        d.circle(*p, 2.45)
    d.label(73, 30, "$e$", size=12)
    d.label(187, 30, "$f$", size=12)
    for x, y in [(17,119), (141,243)]:
        d.line([(x, 12), (y, 12)], "ink", 1.3, "[4 3] 0")
    d.label(130, 12, "$P$", size=12)
    return d


def halves():
    """The two sides of a path can have many edges apiece."""
    d = Ipe(338, 147)
    v, r = (169, 90), (169, 126)
    s, a, b, t = (36, 26), (102.5, 58), (235.5, 58), (302, 26)
    left, right = (77, 112), (261, 112)
    u, w = (128, 26), (210, 26)
    for pts in [[v,r], [left,r,right], [a,u], [b,w]]:
        d.line(pts, "tree", 1.05, layer="tree")
    d.line([s,a,v], BLUE,2.4)
    d.line([v,b,t], RUST,2.4,"[6 2.2] 0")
    for p in (r,v,s,a,b,t,left,right,u,w):
        d.circle(*p,2.4)
    d.label(169,138,"root",size=10.3)
    d.label(169,76,"$v$",size=12)
    d.label(143,62,"$f$",size=11.6)
    d.label(195,62,"$g$",size=11.6)
    d.label(36,11,"$s$",size=12)
    d.label(302,11,"$t$",size=12)
    d.label(63,81,r"At least $k$ colors",BLUE,10.5)
    d.label(275,81,r"At least $k$ colors",RUST,10.5)
    return d


def example():
    """The color on each edge of P is blocked by a different path.
    Numbers are placed next to the line giving that half's color."""
    d = Ipe(462, 180)
    color = {1: BLUE, 2: RUST, 3: GREEN}
    # Each panel specifies the colors on va and vwb for P, and wb and wc for Q.
    stages = [(2, 1, 3, 3, "Tentative colors"),
              (3, 3, 1, 3, "After coloring $P$"),
              (3, 3, 1, 1, "After coloring $Q$")]
    for i, (p, h, q, g, heading) in enumerate(stages):
        x = i*156
        r, v, w = (x+57,140),(x+57,105),(x+96,64)
        a, b, c = (x+13,22),(x+62,22),(x+134,22)
        for pts in ((r,v,a),(v,w,b),(w,c)):
            d.line(pts, "pale", 1, layer="tree")
        # R goes to a. S continues through w to c.
        d.line([(x+53,140),(x+53,106),(x+10,24)],color[1],2)
        d.line([(x+61,140),(x+61,107),(x+99,67),(x+137,25)],color[2],2)
        # The two halves of P and the two halves of Q.
        d.line([(x+16,20),(x+57,98)],color[p],2)
        d.line([(x+57,98),(x+90,64),(x+59,25)],color[h],2)
        d.line([(x+65,19),(x+96,57)],color[q],2)
        d.line([(x+96,57),(x+131,19)],color[g],2)
        for pt in (a,b,c,r):
            d.circle(*pt, 2.35)
        for pt in (v,w):
            d.circle(*pt, 4.3)
        for pt, name in zip((a,b,c),"abc"):
            d.label(pt[0],8,"$"+name+"$",size=11.6)
        for dx,y,n in [(57,151,"r"),(44,109,"v"),(108,73,"w")]:
            d.label(x+dx,y,"$"+n+"$",size=11.7)
        for dx,y,n in [(41,125,"R"),(74,125,"S")]:
            d.label(x+dx,y,"$"+n+"$",color[1 if n=="R" else 2],11)
        for dx, y, digit in [(24,70,1),(46,55,p),(85,93,2),(66,76,h),
                             (69,49,h),(90,34,q),(104,34,g),(127,49,2)]:
            d.label(x+dx,y,"$"+str(digit)+"$",color[digit],11.4)
        d.label(x+74,171,heading,size=10.6)
    for x in (151,307):
        d.line([(x,7),(x,176)],"pale",.7,layer="tree")
    return d


def table():
    """Continue the same example with k=2. The two entries x and y give
    the colors of the downward paths crossing vw. Its three shaded
    columns w,b,c contain all four marks of the final two rows."""
    d = Ipe(446, 173)
    r, v, w = (52,149),(52,103),(95,63)
    a, b, c = (11,26),(65,26),(128,26)
    d.line([r,v,a],"ink",1.45,layer="tree")
    d.line([v,w],BLUE,2.5,layer="tree")
    d.line([b,w,c],"ink",1.45,layer="tree")
    for p in (r,v,w,a,b,c):
        d.circle(*p, 2.45)
    for x,y,lab in [(52,161,"r"),(41,104,"v"),(106,66,"w"),
                    (11,13,"a"),(65,13,"b"),(128,13,"c")]:
        d.label(x,y,"$"+lab+"$",size=11.7)
    x0, x1, step = 151, 224, 35
    x2 = x1+6*step
    xs = [x1+(j+0.5)*step for j in range(6)]
    low, ht = 7, 21
    high = low+6*ht
    for j in (2,4,5):
        d.box(x1+j*step,low,x1+(j+1)*step,high+18)
    d.label((x0+x1)/2, 144, "path",size=10.4)
    d.label(x1+step*1.5, 162, "start",size=10.3)
    d.label(x1+step*4.5, 162, "end",size=10.3)
    for x, lab in zip(xs, "rvwabc"):
        d.label(x,144,"$"+lab+"$",size=11.6)
    for j in range(7):
        y, major = low+ht*j, j%2==0
        d.line([(x0,y),(x2,y)],"tree" if major else "pale",.65,layer="tree")
        x=x1+j*step
        d.line([(x,low),(x,168 if j in (0,3) else high+18)],
               "tree" if j in (0,3,6) else "pale",.65,layer="tree")
    for j in (0,3):
        d.line([(x1+step*j,high+18),(x1+step*(j+3),high+18)],"tree",.55,layer="tree")
    pairs = [(0,3), (0,5), (1,3), (1,4), (2,4), (2,5)]
    for j,(i,h) in enumerate(pairs):
        y=high-ht*(j+.5)
        d.label((x0+x1)/2,y,"$"+"rvwabc"[i]+r"\to "+"rvwabc"[h]+"$",size=11)
        d.circle(xs[i],y,2.6,"tree")
        # If x and y are both red, each of the last two rows has only
        # its start at w left for red. Circle these two positions.
        if j in (4,5):
            d.ring(xs[i],y)
        if j in (1,3):
            d.label(xs[h],y,"$x$" if j==1 else "$y$",RED,13.0)
        else:
            d.circle(xs[h],y,2.6,"ink")
    return d


DRAWINGS = {
    "private": private,
    "star": star,
    "halves": halves,
    "example": example,
    "table": table,
}


def export_pdf(name):
    cli = os.environ.get("IPETOIPE") or shutil.which("ipetoipe")
    if not cli:
        mac = Path("/Applications/Ipe.app/Contents/MacOS/ipetoipe")
        if mac.is_file():
            cli = str(mac)
        else:
            raise SystemExit("Set IPETOIPE to the path of Ipe’s ipetoipe program.")
    with tempfile.TemporaryDirectory(prefix="tree-flow-ipe-") as tmp:
        env = dict(os.environ, IPELATEXDIR=tmp)
        subprocess.run(
            [cli, "-pdf", "-export", name + ".ipe", name + ".pdf"],
            cwd=OUT,
            env=env,
            check=True,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--ipe", action="store_true", help="generate .ipe sources only")
    mode.add_argument(
        "--export", action="store_true", help="export existing .ipe files"
    )
    parser.add_argument("names", nargs="*", help="figure names (default all)")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    for name in args.names or DRAWINGS:
        if name not in DRAWINGS:
            parser.error("unknown figure " + name)
        if not args.export:
            DRAWINGS[name]().save(name)
        if not args.ipe:
            export_pdf(name)


if __name__ == "__main__":
    main()
