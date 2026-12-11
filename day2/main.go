package main

import (
	"errors"
	"fmt"
	"os"
)

var road = map[string]int{
	"r": 0,
	"o": 1,
	"y": 2,
	"g": 3,
	"b": 4,
	"v": 5,
}

func main() {
	data, err := os.ReadFile("input.txt")
	if err != nil {
		os.Exit(1)
	}

	currPos := 0
	total := 0
	for _, r := range string(data) {
		c := string(r)
		if road[c] > currPos {
			total += road[c] - currPos
		} else {
			total += road[c] + (5 - currPos) + 1
		}

		currPos = road[c]
	}

	fmt.Println(total)

	data, err = os.ReadFile("input2.txt")
	if err != nil {
		os.Exit(1)
	}

	occurences := make(map[string]int)
	for _, r := range string(data) {
		c := string(r)
		occurences[c] += 1
	}

	currPos = 0
	total = 0
	for {
		nextC, dist, err := maxDist(occurences, currPos)
		if err != nil {
			break
		}
		occurences[nextC] -= 1
		currPos = road[nextC]
		total += dist
	}

	fmt.Println(total)
}

func maxDist(occurences map[string]int, currPos int) (string, int, error) {
	maxdist := 0
	maxkey := ""
	for k, v := range occurences {
		if v == 0 {
			continue
		}

		currMax := 0
		if road[k] > currPos {
			currMax = road[k] - currPos
		} else {
			currMax = road[k] + (5 - currPos) + 1
		}

		if currMax > maxdist {
			maxdist = currMax
			maxkey = k
		}
	}

	if maxdist == 0 {
		return "", 0, errors.New("occurences is empty")
	}
	return maxkey, maxdist, nil
}
