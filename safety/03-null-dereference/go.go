package main

import "fmt"

func findUser(n string) *string {
	if n == "alice" { e := "alice@example.com"; return &e }
	return nil
}

func main() {
	defer func() {
		if r := recover(); r != nil { fmt.Println("Go     : runtime panic: nil pointer dereference (compiled fine)") }
	}()
	email := findUser("bob")
	fmt.Println(len(*email))
}
