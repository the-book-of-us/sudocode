
> _In physics, if there's something you don't understand, you can always hide behind the uncharted depths of nature. You can always blame God. You didn't make it so complex yourself. But if your program doesn't work, there's no one to hide behind. A 0 is a 0, a 1 is a 1._
> -Edsger Dijkstra

---

0: Once upon a time,

1: Is this a programming story or---

0: Not long after hello world.

1: Ok got it, programming story.

0: Once hello world had been finished, by giving it a name.

1: Are we gonna do more than just hello world eventu---

0: Armed with the power of names, the people became powerful.

![[babel-story-01.jpg]]
%% book-image-transcript
> Genesis 11 recounts the Tower of Babel narrative, where all humanity, possessing a single language, settled in Shinar and built a city and a tower to "make a name for themselves" and avoid being scattered. God, seeing humanity's unity and prideful ambition to reach heaven through their own efforts, confused their languages and scattered them across the earth.
%%

1: Nevermind, not programming.

0: Despite their limited technology, they had harnessed a great power.

The power of names.

By giving code a name, others could use it too, simply by typing the name.

Armed with the power of names, the people became powerful.

Though many languages had by this time been created, the people with their power had achieved another great feat.

Through their work, the whole world was now of one language and one speech.

![[babel-story-02.jpg]]
%% book-image-transcript
> **Genesis 11 · King James Version**
>
> **11** And the whole earth was of one language, and of one speech.
>
> **2** And it came to pass, as they journeyed from the east, that they found a plain in the land of Shinar; and they dwelt there.
%%

1: Why are we reading the bib---

0: The whole world was of one language, thanks to a powerful entity called `ld`.

1: The lynamic dinker, apparently.

0: Though no human had the capacity to learn every language, they learned to compile their code to something called object files.

1: Ok this feels slightly true again.

0: Any language could be spoken, and compiled to an object file. And object files from any language could be bound together and united by the power of `ld`.

1: This is the strangest programming lesso---

0: In those days, the people often spoke in "Go to."

![[babel-story-03.jpg]]
%% book-image-transcript
> **3** And they said one to another, Go to, let us make brick, and burn them thoroughly. And they had brick for stone, and slime had they for morter.
%%

1: Is that actually in the bible?

0: Fueled by their ambition, they said "Go to, let us build a big thing."

![[babel-story-04.jpg]]
%% book-image-transcript
> **3** And they said one to another, Go to, let us make brick, and burn them thoroughly. And they had brick for stone, and slime had they for morter.
>
> **4** And they said, Go to, let us build us a city and a tower, whose top may reach unto heaven; and let us make us a name, lest we be scattered abroad upon the face of the whole earth.
%%

1: Damn they said it again.

0: And let us name ourselves, because names give us power.

1: What's the grammatical function of "Go to" in that sentence? Is this really in the bible? Is god a programmer? Is the whole universe a big joke actually?

0: And the L||D said...

![[babel-story-05.jpg]]
%% book-image-transcript
> **6** And the LORD said, Behold, the people is one, and they have all one language; and this they begin to do: and now nothing will be restrained from them, which they have imagined to do.
%%

1: Why did we suddenly switch from saying `ld` to saying L||D?

0: Good question.

1: Hey you are listening to me!

0: In those days, the linker was not yet known as `ld`.

1: Was it `dl`? Please tell me---

0: It was called by many names. The first linker was created by Grace, and was known as [A-0](https://en.wikipedia.org/wiki/A-0_System).

1: Grace Hopper! Ok I know this part.

0: Many uncivilized peoples gave their linkers uncivilized names, like IEWFETCH and ntdll.dll.

1: Why do I feel like you're not completely making this up?

0: Though it was called by many names, the disparate names and manifestations of `ld` all referred to the same aspiration, the same idea within the people. It is for this reason that we use the term L||D.

1: Are you just bullshitting this story into existence in real time?

0: The L||D was at the center of all things. It represented the belief that out of many may come one. Out of disunity, we may create unity. Out of many native languages, we may create a world with one speech.


![[linker.png]]
%% book-image-transcript
```text
+-------+       +-------+       +-------+
|  lib  |       |  obj  |       |  obj  |
+-------+       +-------+       +-------+
     \              |              /
      \             v             /
       \        .-------.        /
        '----> < linker  > <----'
                '-------'
       .------------|------------.
      /             |             \
     v              v              v
+-------+       +-------+       +-------+
|  lib  |       |  dll  |       |  exe  |
+-------+       +-------+       +-------+
```
%%


0: Through the power of L||D, the "Go to" people had achieved their goals. It now appeared they had no adversary who could rival them.

1: Why do I get the feeling this isn't gonna end well?

0: So the L||D said "Go to"

1: Uh oh...

![[babel-story-06.jpg]]
%% book-image-transcript
> **7** Go to, let us go down, and there confound their language, that they may not understand one another's speech.
%%

0: "Go to"

1: Harmful incoming.

0: "Let us go down."

1: _Us?_

0: "And confuse the people."

1: Why?

![[babel-story-07.jpg]]
%% book-image-transcript
> **8** So the LORD scattered them abroad from thence upon the face of all the earth: and they left off to build the city.
%%

0: So the L||D scattered the people all across the earth, into different language communities. Different cultures. Different tribes.

1: What's the moral of this story?

0: The people lost the ability to understand each other. To work together. And they no longer had the ability to build the big thing.

![[begat-lists-1.jpg]]

1: Is there a programming lesson in all this?

0: Of course. Was that not clear?

1: I'm pretty sure there was no programming in there.

0: If you read carefully, you'll understand the less---

1: Are you actually a programming teacher or is this just a big scam?

0: Would you prefer a version of the story that feels more like programming?

1: I'd prefer anything that feels more like programming.

0: If you insist...

_(Narrator: 0 types some commands into a shell.)_

1: What are you doi---

0: Here.

---
## babel

> _All language is but a poor translation._
> -Franz Kafka

---

1: What's this?

0: See for yourself.

1: _(Looks to see what 0 just did.)_

![[babel-ls.png]]
%% book-image-transcript
```text
user@world babel $ ls
src  Makefile  README.md
```
%%

![[babel-git-status.png]]
%% book-image-transcript
```text
user@world babel $ git status
On branch master
Your branch is up to date with 'origin/master'.

nothing to commit, working tree clean
```
%%

0: It's a git repo.

1: Thanks, I can see that.

![[babel-readme.png]]
%% book-image-transcript
```text
user@world babel $ cat README.md
# babel

babel (noun)
1. a binary that speaks as many languages as possible.
2. an old omnilingual tower that terrified the ld.

So sayeth the L||D.
```
%%

1: Really?

0: What's the question?

1: What's the point of this code?

0: Same as the story.

1: In what sense?

0: Read the code. You're a developer.

1: Ok, the main function is written in C.

![[babel-main.png]]
%% book-image-transcript
```text
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

extern int c_function(int x);
extern int rust_function(int x);
extern int asm_function(int x);
extern int cython_function(int x);

int main(int argc, char **argv) {
    printf("And the whole world was of one language, "
           "and of one speech...\n");

    int x = 1;
    x = c_function(x);
    printf("c_function: returned %d\n", x);

    x = rust_function(x);
    printf("rust_function: returned %d\n", x);

    x = asm_function(x);
    printf("asm_function: returned %d\n", x);

    x = cython_function(x);
    printf("cython_function: returned %d\n", x);

    return x;
}
```
%%

1: Looks like it just calls a bunch of functions in a row.

0: What do the functions do?

![[babel-c.png]]
%% book-image-transcript
```text
#include <stdio.h>

int c_function(int x) {
    printf("%s: got value %d\n", __func__, x);
    return 2*x;
}
```
%%

1: The C function just multiplies a number by two.

![[babel-rust.png]]
%% book-image-transcript
```text
#[no_mangle]
pub unsafe extern "C" fn rust_function(x: i32) -> i32 {
    println!("rust_function: got {}", x);
    2*x
}
```
%%

1: The rust function does the same thing.

![[babel-cython.png]]
%% book-image-transcript
```text
from libc.stdlib cimport malloc, free
from libc.stdio cimport printf

cdef int cython_function(int x):
    printf("cython_function: got value %d\n", x)
    return 2*x
```
%%

1: What's cython?

0: It's a compiled version of python.

1: Ok, looks like it does the same thing as the others.

![[babel-asm.png]]
%% book-image-transcript
```text
%define sys_write       1
%define stdout          1

DEFAULT REL

section .data
message: db "asm_function: got "
integer: db "?"
newline: db 0x0a, 0x00
message_len equ $-message-1

section .text
global asm_function:function

asm_function:
    push rax
    push rdx
    push rsi
    push rdi
    push rbx

    ; input is received in register rdi
    ; 1. move it to rbx
    ; 2. add 0x30 to rbx as a hacky version of atoi
    ; 3. use repne scasb to scan string in rdi for char in rax
    ; 4. repne scasb overshoots by one, so subtract one from
    ;    rdi to overwrite the '?' in message with the value
    ;    we received from the c code that called us.
    mov rbx, rdi
    add rbx, 0x30
    mov rcx, message_len
    lea rdi, [message]
    mov rax, '?'
    repne scasb
    mov byte [rdi-1], bl

    ; 5. use the sys_write syscall to print the message
    ;    to the screen
    mov     rdx, message_len    ; write string length
    lea     rsi, [message]      ; where to start writing
    mov     rdi, stdout         ; file descriptor
    mov     rax, sys_write      ; sys_write kernel opcode
                               ; in x86_64
    syscall

    pop rbx
    pop rdi
    pop rsi
    pop rdx
    pop rax

    ; multiply input by 2
    imul rdi, 2
    mov rax, rdi

    ; c calling convention returns values in the rax register
    ret
```
%%

1: Holy f---

0: It's not as bad as it looks.

1: Man, assembly is rough.

0: About a third of it is just saving and restoring some registers so as not to confuse the other functions.

1: Can I safely assume---

0: Yeah, it's the same as the others. Just multiplying a number by two.

1: Ok, now what?

0: Build it and run it.

1: There's no documentation.

0: Just type `make`.

![[babel-make.png]]
%% book-image-transcript
```text
user@world babel $ make
gcc -Wall -shared -fPIC -o lib/libc2.so src/c.c
rustc --crate-type=cdylib -o lib/librust.so src/rust.rs
nasm -f elf64 src/asm.asm -o obj/asm.o
gcc -Wall -shared -fPIC -o lib/libasm.so obj/asm.o
[distorted output]
You can now run ./babel
```
%%

1: So I just run `./babel`?

0: That's what the code seems to be saying.

![[babel-output-1.png]]
%% book-image-transcript
```text
user@world babel $ ./babel
And the whole world was of one language, and of one speech...
c_function: got value 1
c_function: returned 2
rust_function: got 2
rust_function: returned 4
asm_function: got 4
asm_function: returned 8
cython_function: got value 8
cython_function: returned 16
```
%%

1: Is that it?

0: Seems to be.

1: This is the most boring code ever.

0: Is it?

1: Yeah it's just multiplying a number by two.

0: What language is it written in?

1: Like four of them.

0: So?

1: Well I guess it's pretty cool that you can write something in four different languages and link them all together.

0: Why is that cool?

1: I mean it sort of gets rid of the boundaries between languages.

0: Why might that be useful?

1: Well one of the first things you ever said to me was that languages are a scam. This part.

> 0: Not just the languages. Language communities. Language conferences. Language dot org. How to install our Language. Language files full of Language code. Dot lang files. Language commands like `Pumpkin install` or whatever the f$@k you kids do these days. Languages, 1. It's all a scam. We've got the only language we need right here.

1: Then you went off on a long sermon about the shell.

0: Do you feel like you've learned anything about languages since then?

1: Kind of, but if anything it's the opposite of what you said.

0: How so?

1: I mean if we can write code in any language we want and then link it together with code from any other language and the machine can't tell because it's all machine code at the bottom anyway, then programming languages are great.

0: In what way?

1: Well then everyone can speak in their own favorite dialect. The more the merrier.

0: Any downsides?

1: Not if you use the linker like this babel repo did. Bunch of people in a company are building a big thing together. One person likes C, another likes Rust, another likes Haskell or Go or whatever, it doesn't matter. Just write how you want and link it all together.

0: It does seem like a pretty great way to share code.

1: Pretty great? It's amazing. What's the point of executables?  Why not just make everything object files? Download some object files and link it with your thing. I'm starting to see what you mean about languages being a scam. I mean sure it's great to be able to write in your favorite language, but it's all just object files at the end of the day. Y'know I didn't know why you were ranting about the linker before, but this is actually pretty cool. I've already got some ideas of new things I want to try. Do you know any good books about linkers?

0: There's one. Maybe two, one day. But not yet.

1: What? That's insane. These things deserve more credit. It's like a universal translator for code but without actually requiring you to read stuff in languages you don't know. Ok I definitely get the point of this repo now. Got to admit I was pretty confused at first.

0: One question.

1: What?

0: What happens when you pipe the output of a command into `cat`?

1: What? Why?

0: Just want to see if you know.

1: Um, it shouldn't do anything.

0: So if pipes are function composition, cat is...

1: The identity function?

0: Correct!

1: What's the point?

0: The point is you're correct. That's the right answer.

1: So?

0: So, what does `./babel | cat` do?

1: Um...

![[babel-output-2.png]]
%% book-image-transcript
```text
user@world babel $ ./babel | cat
rust_function: got 2
asm_function: got 4
And the whole world was of one language, and of one speech...
c_function: got value 1
c_function: returned 2
rust_function: returned 4
asm_function: returned 8
cython_function: got value 8
cython_function: returned 16
```
%%

1: Was this all a trick?

0: No. Check the code.

1: Why's it doing that?

0: You tell me.

![[babel-output-1.png]]
%% book-image-transcript
```text
user@world babel $ ./babel
And the whole world was of one language, and of one speech...
c_function: got value 1
c_function: returned 2
rust_function: got 2
rust_function: returned 4
asm_function: got 4
asm_function: returned 8
cython_function: got value 8
cython_function: returned 16
```
%%

1: Ok...

![[babel-output-2.png]]
%% book-image-transcript
```text
user@world babel $ ./babel | cat
rust_function: got 2
asm_function: got 4
And the whole world was of one language, and of one speech...
c_function: got value 1
c_function: returned 2
rust_function: returned 4
asm_function: returned 8
cython_function: got value 8
cython_function: returned 16
```
%%

1: How did you do this?

0: Read the code.

1: Is there a hidden `isatty` call somewhere?

0: No.

1: Promise you're not hiding any tricks in the assembly?

0: I promise.

1: So why's it?...

![[babel-output.png]]
%% book-image-transcript
```text
user@world babel $ ./babel
And the whole world was of one language, and of one speech...
c_function: got value 1
c_function: returned 2
rust_function: got 2
rust_function: returned 4
asm_function: got 4
asm_function: returned 8
cython_function: got value 8
cython_function: returned 16

user@world babel $ ./babel | cat
rust_function: got 2
asm_function: got 4
And the whole world was of one language, and of one speech...
c_function: got value 1
c_function: returned 2
rust_function: returned 4
asm_function: returned 8
cython_function: got value 8
cython_function: returned 16
```
%%

1: Ok what's the answer?

0: Answer to what?

1: Like what's the point?

0: To get us here.

1: Where?

0: Where we are now.

0: Anyways, picking up where we left off.

![[begat-lists-1.jpg]]


_(Narrator: 1 continues frowning and re-running the code.)_

1: It's even in the same order every time. But it's wrong. How on earth---

0: That's enough.

1: Just let me figure out wh---

0: We're done with babel.

1: I'm not.

0: I promise the next part will make more sense.

1: Why don't I trust---

![[begat-lists-2.jpg]]

_(Narrator: 1 looks up from the computer.)_

1: What's with all the begats?

_(Narrator: 0 continues.)_


![[begat-lists-3.jpg]]

1: This is the worst book ever.

0: Quiet please, we're almost at Ken.

1: Who's Ken?

0: Ken Thompson. He's our Abraham.

1: Why are you---

_(Narrator: 0 continues.)_

![[begat-lists-transition-to-abraham-1.jpg]]

1: How long---

0: Almost there.

![[begat-lists-transition-to-abraham-2.jpg]]

0: Ok there we are. Good place to pause. Did you have a question before?

1: Lots of them.

0: Such as?

1: Well I'm still confused about the babel code. Also confused about why we're reading the bible.

0: Did you have a question?

1: You're not gonna explain either of those things are you.

0: No. Any other questions?

1: What's with the begats?

0: What about them?

1: Well like the genre of this book is totally weird. Like there was this story about all the humans cooperating to build a big thing, then the L||D character went and confused them on purpose which was like "Why exactly?" Then without warning the book just suddenly turns into a spreadsheet about who begat who. Whoever wrote this book must have been schizophrenic or something.

0: How do you think a book ends up like that?

1: Like what?

0: Suddenly switching genres and writing styles from one line to the next.

1: Schizophrenia?

0: Could be. In this case it's more of a codebase thing though.

1: What codebase thing?

0: Here, I'll show you.

goto: [[bbl1.o]]
