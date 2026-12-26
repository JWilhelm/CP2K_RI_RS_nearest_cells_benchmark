"""Do levels that are degenerate in PBE split in G0W0, and does this change the result of a mandatory test?
Reads bandstructure_SCF_and_G0W0 of finished runs, computes nothing new. Levels of one k-point that are equal in PBE within 1 meV and have the same
expectation value of the PBE exchange-correlation potential within 1 meV form a group; two different bands that cross by accident differ in the latter.
For every run: VBM and CBM as printed (highest occupied, lowest empty G0W0 level) and with the mean of each group, the splitting of the groups at both band
edges and the largest splitting of groups that lie entirely in the highest three occupied bands, over all k-points of the file.
The exchange part of the largest splitting is given as well: it contains no analytic continuation, so it comes from the RI-RS fit.
Usage: python3 splitting_of_degenerate_levels.py <file with lines: element crystal run-folder-of-5Z run-folder-with-softer-functions [more runs, summed]>"""
import re
import sys

EQUAL_IN_PBE = 1.05e-3    # eV; 1 meV and the rounding of the three printed decimals
NUMBER_OF_HIGHEST_BANDS = 3


def k_points(folder):
    """list of (coordinate, spin, [(band, occupied, PBE energy, G0W0 energy, exchange self-energy, PBE exchange-correlation potential)])"""
    result = []
    for line in open(f"{folder}/bandstructure_SCF_and_G0W0", encoding="utf-8", errors="replace"):
        head = re.match(r"\s*kpoint:\s*(\d+)\s+coordinate:\s+(\S+)\s+(\S+)\s+(\S+)(?:\s+spin:\s*(\d+))?", line)
        if head:
            result.append((" ".join(head.groups()[1:4]), head.group(5) or "1", []))
            continue
        level = re.match(r"\s*(\d+)\s+\((occ|vir)\)\s+\d+\s+(\S+)\s+\S+\s+(\S+)\s+(\S+)\s+(-?[\d.]+)", line)
        if level:
            result[-1][2].append((int(level[1]), level[2] == "occ", float(level[3]), float(level[6]), float(level[4]), float(level[5])))
    return result


def groups_of_degenerate_levels(levels):
    groups = []
    for level in levels:
        if groups and groups[-1][-1][1] == level[1] and all(abs(level[i] - groups[-1][-1][i]) <= EQUAL_IN_PBE for i in (2, 5)):
            groups[-1].append(level)
        else:
            groups.append([level])
    return groups


def energies(group):
    return [level[3] for level in group]


def mean(group):
    return sum(energies(group))/len(group)


def splitting(group):
    return 1000*(max(energies(group)) - min(energies(group)))


def analyse(folder):
    edges = {"printed": [], "averaged": []}
    top, bottom, inner = [], [], (0.0, "-", 0, 0.0)
    for coordinate, _, levels in k_points(folder):
        groups = groups_of_degenerate_levels(levels)
        occupied, empty = [g for g in groups if g[0][1]], [g for g in groups if not g[0][1]]
        top.append((max(max(energies(g)) for g in occupied), max(map(mean, occupied)), max(occupied, key=lambda g: max(energies(g))), max(occupied, key=mean), coordinate))
        bottom.append((min(min(energies(g)) for g in empty), min(map(mean, empty)), min(empty, key=lambda g: min(energies(g))), min(empty, key=mean), coordinate))
        highest = max(level[0] for g in occupied for level in g)
        for g in occupied:
            if g[-1][0] > highest - NUMBER_OF_HIGHEST_BANDS and splitting(g) > inner[0]:
                exchange = [level[4] for level in g]
                inner = (splitting(g), coordinate, len(g), 1000*(max(exchange) - min(exchange)))
    for index, kind in enumerate(edges):
        vbm, cbm = max(t[index] for t in top), min(b[index] for b in bottom)
        edges[kind] = [vbm, cbm, cbm - vbm, min(b[index] - t[index] for t, b in zip(top, bottom))]
    vbm, cbm = max(top, key=lambda t: t[0]), min(bottom, key=lambda b: b[0])
    return edges, (splitting(vbm[2]), len(vbm[2]), vbm[4]), (splitting(cbm[2]), len(cbm[2]), cbm[4]), inner, len(top)


def main():
    print("element;crystal;run;k-points;VBM splitting meV (levels, k);CBM splitting meV (levels, k);largest in the highest three bands meV (k, levels, exchange part);"
          "change as printed VBM/CBM/indirect/direct meV;change with the mean")
    for line in open(sys.argv[1]):
        if not line.strip() or line.startswith("#"):
            continue
        element, crystal, first, *others = line.split()
        try:
            runs = [analyse(folder) for folder in (first, *others)]
        except (OSError, ValueError) as problem:
            print(element, crystal, "NOT READ:", problem, sep=";")
            continue
        total = {"printed": [0.0]*4, "averaged": [0.0]*4}
        for number, (edges, vbm, cbm, inner, count) in enumerate(runs):
            change = {kind: [1000*(a - b) for a, b in zip(edges[kind], runs[0][0][kind])] for kind in edges}
            for kind in total:
                total[kind] = [a + b for a, b in zip(total[kind], change[kind])]
            show = lambda values: "/".join(f"{v:+.0f}" for v in values) if number else "-"
            print(element, crystal, (first, *others)[number].split("/")[-1], count, f"{vbm[0]:.0f} ({vbm[1]}, {vbm[2]})", f"{cbm[0]:.0f} ({cbm[1]}, {cbm[2]})",
                  f"{inner[0]:.0f} ({inner[1]}, {inner[2]}, {inner[3]:.0f})", show(change["printed"]), show(change["averaged"]), sep=";")
        if len(others) > 1:
            print(element, crystal, "SUM", "", "", "", "", *("/".join(f"{v:+.0f}" for v in total[kind]) for kind in total), sep=";")


main()
