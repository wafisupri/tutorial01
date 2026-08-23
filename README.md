# tutorial01

**My coding tutorial playground — first programs in 20 languages.**

![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)
![Ruby](https://img.shields.io/badge/Ruby-CC342D?style=for-the-badge&logo=ruby&logoColor=white)
![PHP](https://img.shields.io/badge/PHP-777BB4?style=for-the-badge&logo=php&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=for-the-badge&logo=c&logoColor=black)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
![Java](https://img.shields.io/badge/Java-E76F00?style=for-the-badge&logo=java&logoColor=white)
![C#](https://img.shields.io/badge/C%23-512BD4?style=for-the-badge&logo=dotnet&logoColor=white)
![Zig](https://img.shields.io/badge/Zig-F7A41D?style=for-the-badge&logo=zig&logoColor=black)
![Haskell](https://img.shields.io/badge/Haskell-5D4F85?style=for-the-badge&logo=haskell&logoColor=white)
![OCaml](https://img.shields.io/badge/OCaml-EC6813?style=for-the-badge&logo=ocaml&logoColor=white)
![Elixir](https://img.shields.io/badge/Elixir-4B275F?style=for-the-badge&logo=elixir&logoColor=white)
![Erlang](https://img.shields.io/badge/Erlang-A90533?style=for-the-badge&logo=erlang&logoColor=white)
![Swift](https://img.shields.io/badge/Swift-F05138?style=for-the-badge&logo=swift&logoColor=white)
![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?style=for-the-badge&logo=kotlin&logoColor=white)
![SQL](https://img.shields.io/badge/SQL%20(SQLite)-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Made with CLI Agents](https://img.shields.io/badge/Made%20with-CLI%20Agents-6C5CE7?style=for-the-badge)

</div>

I just started learning to program. This is where I practice every new language I pick up — so everything here is deliberately small, simple, and very much "first program ever" energy. Every program prints the same two lines:

```
Hello World!
I am Vibe-Coding this text on <tool> with <language>
```

## The Experiment (Multi-AI Collaboration)

This project involves **5 AI systems**:

| Tool / AI Layer | Model(s) | Role in Project | Example Langs |
|---|---|---|---|
| **Kimi Code CLI** | DeepSeek V4 Flash Free | Scaffolded all 20 programs, verified each one runs | All 20 languages |
| **OpenCode** | — | Credit line inside the Go program | Go |
| **Cursor** | — | Credit line inside the Rust program | Rust |
| **Meta AI** | Llama 3.1 405B | Documentation, README structure | README itself |
| **Gemini 3.1 Pro (Desktop)** | — | Author of the final README layout and design structure | Layout design |

**Total: 20 programs • 20 languages • 5 AI families • 1 MacBook (Silver MBN [MacBook Neo])**

## You Try Too — Languages I've Tried So Far

| Language | File | Run it with | Done through |
|---|---|---|---|
| Go | `main.go` | `go run main.go` | OpenCode |
| Rust | `hello-rust/src/main.rs` | `cd hello-rust && cargo run` | Cursor |
| Ruby | `main.rb` | `ruby main.rb` | Kimi Code CLI |
| PHP | `main.php` | `php main.php` | Kimi Code CLI |
| Python | `main.py` | `python3 main.py` | Kimi Code CLI |
| TypeScript | `main.ts` | `node main.ts` | Kimi Code CLI |
| JavaScript | `main.js` | `node main.js` | Kimi Code CLI |
| Bash | `main.sh` | `bash main.sh` | Kimi Code CLI |
| C | `main.c` | `clang main.c -o main && ./main` | Kimi Code CLI |
| C++ | `main.cpp` | `clang++ main.cpp -o main && ./main` | Kimi Code CLI |
| Java | `Main.java` | `javac Main.java && java Main` | Kimi Code CLI |
| C# | `main.cs` | `dotnet run main.cs` | Kimi Code CLI |
| Zig | `main.zig` | `zig run main.zig` | Kimi Code CLI |
| Haskell | `main.hs` | `runhaskell main.hs` | Kimi Code CLI |
| OCaml | `main.ml` | `ocaml main.ml` | Kimi Code CLI |
| Elixir | `main.exs` | `elixir main.exs` | Kimi Code CLI |
| Erlang | `main.erl` | `erlc -o /tmp main.erl && erl -noshell -pa /tmp -s main main -s init stop` | Kimi Code CLI |
| Swift | `main.swift` | `swift main.swift` | Kimi Code CLI |
| Kotlin | `main.kt` | `kotlinc main.kt -include-runtime -d main.jar && java -jar main.jar` | Kimi Code CLI |
| SQL | `main.sql` | `sqlite3 :memory: < main.sql` | Kimi Code CLI |

## The Languages (Deep Dive)

### Go
```go
package main

import "fmt"

func main() {
	fmt.Println("Hello World!")
	fmt.Println("I am Vibe-Coding this text on OpenCode with Go")
}
```
**Run:** `go run main.go`
*Done through: OpenCode (credit line inside the program)*

### Rust
```rust
fn main() {
    println!("Hello World!");
    println!("I am Vibe-Coding this text on Cursor with Rust.");
}
```
**Run:** `cd hello-rust && cargo run`
*Done through: Cursor (credit line inside the program)*

### Ruby
```ruby
puts "Hello World!"
puts "I am Vibe-Coding this text on Kimi Code CLI with Ruby"
```
**Run:** `ruby main.rb`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### PHP
```php
<?php
echo "Hello World!\n";
echo "I am Vibe-Coding this text on Kimi Code CLI with PHP\n";
```
**Run:** `php main.php`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### Python
```python
print("Hello World!")
print("I am Vibe-Coding this text on Kimi Code CLI with Python")
```
**Run:** `python3 main.py`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### TypeScript
```typescript
console.log("Hello World!");
console.log("I am Vibe-Coding this text on Kimi Code CLI with TypeScript");
```
**Run:** `node main.ts`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### JavaScript
```javascript
console.log("Hello World!");
console.log("I am Vibe-Coding this text on Kimi Code CLI with JavaScript");
```
**Run:** `node main.js`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### Bash
```bash
#!/bin/bash
echo "Hello World!"
echo "I am Vibe-Coding this text on Kimi Code CLI with Bash"
```
**Run:** `bash main.sh`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### C
```c
#include <stdio.h>

int main(void) {
    printf("Hello World!\n");
    printf("I am Vibe-Coding this text on Kimi Code CLI with C\n");
    return 0;
}
```
**Run:** `clang main.c -o main && ./main`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### C++
```cpp
#include <iostream>

int main() {
    std::cout << "Hello World!" << std::endl;
    std::cout << "I am Vibe-Coding this text on Kimi Code CLI with C++" << std::endl;
    return 0;
}
```
**Run:** `clang++ main.cpp -o main && ./main`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### Java
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello World!");
        System.out.println("I am Vibe-Coding this text on Kimi Code CLI with Java");
    }
}
```
**Run:** `javac Main.java && java Main`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### C#
```csharp
Console.WriteLine("Hello World!");
Console.WriteLine("I am Vibe-Coding this text on Kimi Code CLI with C#");
```
**Run:** `dotnet run main.cs`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### Zig
```zig
const std = @import("std");

pub fn main() void {
    std.debug.print("Hello World!\n", .{});
    std.debug.print("I am Vibe-Coding this text on Kimi Code CLI with Zig\n", .{});
}
```
**Run:** `zig run main.zig`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### Haskell
```haskell
main = do
    putStrLn "Hello World!"
    putStrLn "I am Vibe-Coding this text on Kimi Code CLI with Haskell"
```
**Run:** `runhaskell main.hs`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### OCaml
```ocaml
let () =
  print_endline "Hello World!";
  print_endline "I am Vibe-Coding this text on Kimi Code CLI with OCaml"
```
**Run:** `ocaml main.ml`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### Elixir
```elixir
IO.puts("Hello World!")
IO.puts("I am Vibe-Coding this text on Kimi Code CLI with Elixir")
```
**Run:** `elixir main.exs`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### Erlang
```erlang
-module(main).
-export([main/0]).

main() ->
    io:format("Hello World!~n"),
    io:format("I am Vibe-Coding this text on Kimi Code CLI with Erlang~n").
```
**Run:** `erlc -o /tmp main.erl && erl -noshell -pa /tmp -s main main -s init stop`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### Swift
```swift
print("Hello World!")
print("I am Vibe-Coding this text on Kimi Code CLI with Swift")
```
**Run:** `swift main.swift`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### Kotlin
```kotlin
fun main() {
    println("Hello World!")
    println("I am Vibe-Coding this text on Kimi Code CLI with Kotlin")
}
```
**Run:** `kotlinc main.kt -include-runtime -d main.jar && java -jar main.jar`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

### SQL
```sql
.mode list
SELECT 'Hello World!';
SELECT 'I am Vibe-Coding this text on Kimi Code CLI with SQL';
```
**Run:** `sqlite3 :memory: < main.sql`
*Done through: Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])*

## How to Run Locally

```bash
git clone https://github.com/wafisupri/tutorial01.git
cd tutorial01
# pick a language
go run main.go
python3 main.py
cargo run  # Rust (repo root)
cd hello-rust && cargo run
```

## Repository Structure

```
tutorial01/
├── main.go        ← Go
├── main.py        ← Python
├── main.ts        ← TypeScript
├── main.js        ← JavaScript
├── main.sh        ← Bash
├── main.c         ← C
├── main.cpp       ← C++
├── Main.java      ← Java
├── main.cs        ← C#
├── main.zig       ← Zig
├── main.hs        ← Haskell
├── main.ml        ← OCaml
├── main.exs       ← Elixir
├── main.erl       ← Erlang
├── main.swift     ← Swift
├── main.kt        ← Kotlin
├── main.rb        ← Ruby
├── main.php       ← PHP
├── main.sql       ← SQL (SQLite)
├── hello-rust/    ← Rust (Cursor version)
│   └── src/
│       └── main.rs
└── README.md      ← this file
```

## 🇧🇳 New: Brunei AI Vision

A new project folder has landed! See [`brunei-ai-vision/`](./brunei-ai-vision/) — a strategy for building a **national AI for Brunei Darussalam** using Small Language Models + Retrieval-Augmented Generation. Includes a full conversation transcript and a phased build plan starting from zero budget.

---

## Roadmap

- [ ] **C LRU Cache** — Thread-safe LRU cache in pure C with tests (`lru_cache.c`)
- [ ] **Next.js + tRPC + Prisma Stack** — Scaffold full-stack playground (`next-trpc-prisma/`) with vibe-coded Hello API
- [x] **Brunei AI Vision** — SLM + RAG strategy for a national AI (`brunei-ai-vision/`)
- [ ] **SQL Migration Tasks** — Migration playground: up/down, seed, rollback
- [ ] **Haskell / OCaml Deep Dive** — Functional hello worlds + pattern matching showcase
- [ ] **WASM Target** — Compile Go / Rust hellos to WASM and run in browser

*This README layout and presentation were drafted by **Meta AI** as a rebuild proposal and reconciled by **Kimi Code CLI** against the actual repository. All 20 programs were scaffolded with Kimi Code CLI (DeepSeek V4 Flash Free) on MacBook (Silver MBN [MacBook Neo]); the Go and Rust programs carry OpenCode / Cursor credit lines in their code. August 2026*

## Changelog

- **2026-08-07 — v1.3** — Dark mode contrast pass on `index.html` by **Kimi Code CLI** (DeepSeek V4 Flash Free) on MacBook (Silver MBN [MacBook Neo]): added an explicit `[data-theme="dark"]` CSS block so the background actually renders dark regardless of system color-scheme preference, then lifted the dark palette so content pops in a dark room — page background `#020617`, content cards `#1e293b` (~25% lighter), borders `#475569`, softer text tones (`#f1f5f9` / `#d1d5db`), and a brighter hover shade `#334155`.
- **2026-08-04 — v1.2** — `index.html` polish pass by **Kimi Code CLI** (DeepSeek V4 Flash Free (New), thinkingP: max ~) on MacBook (Silver MBN [MacBook Neo]): fixed code-block rendering in the C/C++/OCaml/Erlang/Kotlin/SQL cards, removed a duplicated section anchor, fixed the light-mode navbar and theme icon on load, standardized run commands (`clang`/`clang++`, `runhaskell`, `erlc -o /tmp`), and made language badges jump to their deep-dive cards.
- **2026-08-04 — v1.1** — Added the `index.html` web interface (Kimi Code CLI · DeepSeek V4 Flash Free · MacBook (Silver MBN [MacBook Neo])).