package main

import (
	"bufio"
	"fmt"
	"os"
	"sort"
	"strconv"
	"strings"
)

func ReadInput(path string) map[int]int {
	f, err := os.Open(path)
	if err != nil {
		panic(err)
	}
	defer f.Close()

	nums := make(map[int]int)

	scanner := bufio.NewScanner(f)
	for line := 1; scanner.Scan(); line++ {
		text := strings.TrimSpace(scanner.Text())
		if text == "" {
			continue // just ot skip blank lines
		}
		n, err := strconv.Atoi(text)
		if err != nil {
			panic(fmt.Errorf("line %d: invalid number %q: %w", line, text, err))
		}
		nums[n]++
	}
	return nums
}

func LeastOftenIDs(counts map[int]int) []int {
	nums := make([]int, 0, len(counts))
	for n := range counts {
		nums = append(nums, n)
	}

	sort.Slice(nums, func(i, j int) bool {
		if counts[nums[i]] == counts[nums[j]] {
			return nums[i] > nums[j]
		}
		return counts[nums[i]] < counts[nums[j]]
	})

	if len(nums) > 3 {
		nums = nums[:3]
	}
	return nums
}

func main() {
	fmt.Println("Start calculating day 1, part 2 answer...")

	nums := ReadInput("input.txt")
	fmt.Println("ID;")

	MostOftenIDs := LeastOftenIDs(nums)
	answer := 1

	for _, n := range MostOftenIDs {
		fmt.Println(n)
		answer *= n
	}

	fmt.Printf("Answer is: %d\n", answer)
}
