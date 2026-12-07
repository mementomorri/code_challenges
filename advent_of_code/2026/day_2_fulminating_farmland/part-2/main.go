package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func CountLights(path string) map[string]int {
	f, err := os.Open(path)
	if err != nil {
		panic(err)
	}
	defer f.Close()

	lights := make(map[string]int)
	scanner := bufio.NewScanner(f)
	for line := 1; scanner.Scan(); line++ {
		text := strings.TrimSpace(scanner.Text())
		for characterN := range text {
			lights[string(text[characterN])]++
		}
	}
	return lights
}

func CalculateTravaledDistance(program []string) int {
	lights := map[string]int{
		"r": 1,
		"o": 2,
		"y": 3,
		"g": 4,
		"b": 5,
		"v": 6,
	}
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

func CalculateLargestDistance(lights map[string]int) int {
	bestOrder := "rvbgyo"
	answer := 0
	ourLights := []string{}
	light := ""

	for _, c := range bestOrder {
		light = string(c)
		_, ok := lights[light]
		if ok && light != "r" {
			ourLights = append(ourLights, light)
			answer += (lights[light] - 1) * 6
		} else {
			answer += lights[light] * 6
		}
	}

	return answer + CalculateTravaledDistance(ourLights)
}

func main() {
	fmt.Println("Start calculating answer for day 2, part 2...")
	frequencyOfLights := CountLights("input.txt")
	answer := CalculateLargestDistance(frequencyOfLights)
	fmt.Printf("Maximum travaled distance is: %d\n", answer) // 6247
}
