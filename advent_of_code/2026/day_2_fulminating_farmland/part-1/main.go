package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func CalculateTravaledDistance(path string, lights map[string]int) int {
	f, err := os.Open(path)
	if err != nil {
		panic(err)
	}
	defer f.Close()

	currentPosition := "r"
	traveledDistance := 0
	distance := 0

	scanner := bufio.NewScanner(f)
	for line := 1; scanner.Scan(); line++ {
		text := strings.TrimSpace(scanner.Text())
		if text == "" {
			continue // just to skip blank lines
		}
		for characterN := range text {
			nextPosition := string(text[characterN])
			if currentPosition == nextPosition {
				distance = 6
			} else if lights[nextPosition] < lights[currentPosition] {
				distance = 6 - (lights[currentPosition] - lights[nextPosition])
			} else {
				distance = lights[nextPosition] - lights[currentPosition]
			}
			traveledDistance += distance
			currentPosition = nextPosition
		}
	}
	return traveledDistance
}

func main() {
	SequenceOfLights := map[string]int{
		"r": 1,
		"o": 2,
		"y": 3,
		"g": 4,
		"b": 5,
		"v": 6,
	}
	fmt.Println("Start calculating answer for day 2, part 1...")
	distance := CalculateTravaledDistance("input.txt", SequenceOfLights)
	fmt.Printf("Travaled distance is: %d\n", distance)
}
