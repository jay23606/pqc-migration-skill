package main

type builder struct{}

func (b *builder) Sign(name string) string { return name }

func run(b *builder) string {
	return b.Sign("release-notes")
}
