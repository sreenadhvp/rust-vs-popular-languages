package main

import (
	"fmt"
	"os"
	"strconv"
)

type Node struct{ l, r *Node }

func make_(d int) *Node {
	if d == 0 { return &Node{} }
	return &Node{make_(d - 1), make_(d - 1)}
}
func check(n *Node) int {
	if n.l == nil { return 1 }
	return 1 + check(n.l) + check(n.r)
}
func main() {
	N := 16
	if len(os.Args) > 1 { N, _ = strconv.Atoi(os.Args[1]) }
	stretch := check(make_(N + 1))
	long := make_(N)
	total := 0
	for d := 4; d <= N; d += 2 {
		it := 1 << (N - d + 4)
		for i := 0; i < it; i++ { total += check(make_(d)) }
	}
	fmt.Printf("stretch=%d total=%d long=%d\n", stretch, total, check(long))
}
