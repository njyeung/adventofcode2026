import { readFileSync } from 'node:fs';

const text = readFileSync('./input.txt', 'utf-8');
const lines = text.split("\n")

const varlookup = new Map<string, number>();
var counter = 0;
// parsing hell
lines.forEach((line: string) => {
    const s = line.split(" ")
    
    var unique = s[0]
    if (!varlookup.has(unique+"x")) {
        varlookup.set(unique + "x", counter++)
        varlookup.set(unique + "y", counter++)
    }
    if (s[2] == "between") {
        unique = s[s.length-1] 
        if (!varlookup.has(unique+"x")) {
            varlookup.set(unique + "x", counter++)
            varlookup.set(unique + "y", counter++)
        }
        unique = s[s.length-3]
        if (!varlookup.has(unique+"x")) {
            varlookup.set(unique + "x", counter++)
            varlookup.set(unique + "y", counter++)
        }
    }
    if (s[3] == "from") {
        unique = s[s.length-1]
        if (!varlookup.has(unique+"x")) {
            varlookup.set(unique + "x", counter++)
            varlookup.set(unique + "y", counter++)
        }
    }
})

// Ax Ay UNIQUEx Uniquey... rhs
var solu: number[][] = Array.from({ length: lines.length*2 }, () => new Array(varlookup.size*2 + 1).fill(0))
const RHS = varlookup.size*2

// build matrix
counter = 0;
lines.forEach((line: string) => {
    const res = line.split(" ")
    const v = res[0]
    if (res[2] === "at") {
        const [coordx, coordy] = res[3].split(",")
        solu[counter][varlookup.get(`${v}x`)!] = 1
        solu[counter][RHS] = Number.parseInt(coordx)
        solu[counter + 1][varlookup.get(`${v}y`)!] = 1
        solu[counter + 1][RHS] = Number.parseInt(coordy)
    }
    else if (res[2] === "between") {
        const first = res[3]
        const second = res[5]
        solu[counter][varlookup.get(`${v}x`)!] = -1
        solu[counter][varlookup.get(`${first}x`)!] = 0.5
        solu[counter][varlookup.get(`${second}x`)!] = 0.5
        solu[counter][RHS] = 0
        solu[counter + 1][varlookup.get(`${v}y`)!] = -1
        solu[counter + 1][varlookup.get(`${first}y`)!] = 0.5
        solu[counter + 1][varlookup.get(`${second}y`)!] = 0.5
        solu[counter + 1][RHS] = 0
    }
    else {
        const from = res[4]
        const [offsetx, offsety] = res[2].split(",")
        solu[counter][varlookup.get(`${v}x`)!] = 1
        solu[counter][varlookup.get(`${from}x`)!] = -1
        solu[counter][RHS] = Number.parseInt(offsetx)
        solu[counter + 1][varlookup.get(`${v}y`)!] = 1
        solu[counter + 1][varlookup.get(`${from}y`)!] = -1
        solu[counter + 1][RHS] = Number.parseInt(offsety)
    }

    counter += 2;
})


var pivot_row = 0
for (var col = 0; col < varlookup.size*2; col++) { // skip rhs
    if (pivot_row == lines.length * 2) {
        break;
    }
    
    // find max(row[col]) for every row
    var bestIndex = 0
    for (var i = pivot_row; i<solu.length; i++) {
        if(Math.abs(solu[i][col]) > Math.abs(solu[bestIndex][col])) bestIndex = i
    }
    if (Math.abs(solu[bestIndex][col]) < 0.00001) {
        continue
    }

    // swap
    const tmp = solu[pivot_row]
    solu[pivot_row] = solu[bestIndex]
    solu[bestIndex] = tmp

    // scale
    const pivot: number = solu[pivot_row][col]
    for (var i = 0; i<solu[pivot_row].length; i++) {
        solu[pivot_row][i] = solu[pivot_row][i] / pivot
    }

    // eliminate
    for (var rowIndex = 0; rowIndex < solu.length; rowIndex++) {
        if (rowIndex == pivot_row) continue
        const factor = solu[rowIndex][col]
        for (var i = 0; i<solu[rowIndex].length; i++) {
            solu[rowIndex][i] = solu[rowIndex][i] - solu[pivot_row][i] * factor
        }
    }

    pivot_row += 1
}

// hard coded solution
var GGx = 0 
var GGy = 0
var DFVGMWx = 0
var DFVGMWy = 0
for (const row of solu) {
    if (row[varlookup.get("GGx")!] == 1) {
        GGx = row[RHS]
    }
    if (row[varlookup.get("GGy")!] == 1) {
        GGy = row[RHS]
    }

    if (row[varlookup.get("DFVGMWx")!] == 1) {
        DFVGMWx = row[RHS]
    }
    if (row[varlookup.get("DFVGMWy")!] == 1) {
        DFVGMWy = row[RHS]
    }
}

// (X + DFVGMW)/2 = GG
// X = (GG*2 - DFVGMW)
console.log(`${(GGx*2 - DFVGMWx)},${(GGy*2 - DFVGMWy)}`)