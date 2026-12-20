// Go: bounds-checked at runtime -> panic (safe, but found only when it runs).
package main

import "fmt"

func main() {
	username := [8]byte{'a', 'l', 'i', 'c', 'e'}
	fmt.Print("Go     : ")
	defer func() {
		if recover() != nil {
			fmt.Println("   <- runtime panic at index 8, nothing leaked")
		}
	}()
	for i := 0; i < 24; i++ {
		ch := username[i]
		if ch == 0 { ch = '.' }
		fmt.Printf("%c", ch)
	}
}
