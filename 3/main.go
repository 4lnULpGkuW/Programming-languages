package main

import (
	"crypto/sha3"
	"encoding/hex"
	"fmt"
	"log"
	"math/rand"
	"os"
	"strconv"
	"sync"
	"time"
)

type Token struct {
	Data          string
	RecipientHash string
	TTL           int
}

var numNodes int

func calculateHash(id int) string {
	data := []byte(strconv.Itoa(id))
	hash := sha3.Sum256(data)
	return hex.EncodeToString(hash[:])
}

func runNode(id int, in <-chan Token, out chan<- Token, wg *sync.WaitGroup) {
	defer wg.Done()
	myHash := calculateHash(id)

	for token := range in {
		time.Sleep(100 * time.Millisecond)

		if token.RecipientHash == myHash {
			log.Printf("[Node %d] RECEIVED message: '%s'. TTL left: %d", id, token.Data, token.TTL)

			newDestID := rand.Intn(numNodes)
			for newDestID == id {
				newDestID = rand.Intn(numNodes)
			}

			newMsg := fmt.Sprintf("Hello from Node %d", id)
			newToken := Token{
				Data:          newMsg,
				RecipientHash: calculateHash(newDestID),
				TTL:           numNodes + 2,
			}

			log.Printf("[Node %d] GENERATING new message for Node %d (Hash: %s...)", id, newDestID, newToken.RecipientHash[:6])
			out <- newToken

		} else {
			token.TTL -= 1
			if token.TTL <= 0 {
				log.Printf("[Node %d] TTL expired. Token dropped.", id)
				continue
			}

			log.Printf("[Node %d] FORWARDING to next node (TTL: %d)", id, token.TTL)
			out <- token
		}
	}
}

func main() {
	if len(os.Args) < 2 {
		fmt.Println("Usage: go run main.go <number_of_nodes>")
		return
	}

	var err error
	numNodes, err = strconv.Atoi(os.Args[1])
	if err != nil || numNodes < 2 {
		log.Fatal("Error: number of nodes must be an integer >= 2")
	}

	log.Printf("Starting TokenRing with %d nodes (Go 1.25 / SHA3)...", numNodes)

	channels := make([]chan Token, numNodes)
	for i := 0; i < numNodes; i++ {
		channels[i] = make(chan Token, 10)
	}

	var wg sync.WaitGroup

	for i := 0; i < numNodes; i++ {
		wg.Add(1)
		nextIndex := (i + 1) % numNodes
		go runNode(i, channels[i], channels[nextIndex], &wg)
	}

	targetNode := 1
	if targetNode >= numNodes {
		targetNode = 0
	}

	initialRecipientID := rand.Intn(numNodes)
	initialToken := Token{
		Data:          "Genesis Token",
		RecipientHash: calculateHash(initialRecipientID),
		TTL:           numNodes + 5,
	}

	log.Printf("[MAIN] Sending first token to Node %d (Target Recipient: Node %d)", targetNode, initialRecipientID)
	
	channels[targetNode] <- initialToken

	wg.Wait()
}