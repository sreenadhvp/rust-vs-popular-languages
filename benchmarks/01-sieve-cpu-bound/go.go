package main

import (
	"fmt"
	"os"
	"strconv"
)

func main() {
	n := 50000000
	if len(os.Args) > 1 { n, _ = strconv.Atoi(os.Args[1]) }
	p := make([]bool, n+1)
	for i := 2; i <= n; i++ { p[i] = true }
	for i := 2; i*i <= n; i++ {
		if p[i] { for j := i * i; j <= n; j += i { p[j] = false } }
	}
	c := 0
	for _, b := range p { if b { c++ } }
	fmt.Println(c)
}
