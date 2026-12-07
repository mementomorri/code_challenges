package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

func LoadInput(path string) []byte {
	input, err := os.ReadFile(path)
	if err != nil {
		log.Fatal(err)
	}
	return []byte(strings.TrimSpace(string(input)))
}

func CalculateTravaledDistance(program []byte, lights map[string]int) int {
	currentPosition := "r"
	traveledDistance := 0
	distance := 0

	for characterN := range program {
		nextPosition := string(program[characterN])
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
	input := LoadInput("input.txt")
	distance := CalculateTravaledDistance(input, SequenceOfLights)
	fmt.Printf("Travaled distance is: %d\n", distance)
}
