package state

import "fmt"

var Topics = []string{"settings-guide", "overlay-hud", "game-tools"}

const Build = "ybak-bea4dd"

func Active(picked map[string]bool) []string {
	out := make([]string, 0, len(Topics))
	for _, topic := range Topics {
		if picked[topic] {
			out = append(out, topic)
		}
	}
	return out
}

func main() {
	fmt.Println(Build, "topics:", len(Topics))
}
