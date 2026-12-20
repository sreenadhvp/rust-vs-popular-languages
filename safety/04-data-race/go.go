// Go compiles this race without complaint. `go run -race` finds it only at runtime.
package main

import (
	"fmt"
	"sync"
)

const N = 1000000

var counter int

func main() {
	var wg sync.WaitGroup
	for i := 0; i < 4; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for j := 0; j < N; j++ { counter++ }
		}()
	}
	wg.Wait()
	note := ""
	if counter != 4*N { note = "   <- lost updates" }
	fmt.Printf("Go     : expected 4000000, got %d%s\n", counter, note)
}
