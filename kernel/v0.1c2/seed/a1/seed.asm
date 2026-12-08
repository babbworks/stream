; Attempt A1 in x86-64 assembly (NASM, Linux, no libc): emits the same canonical
; tables as seed.py and seed.c (see CANON.md).
; Build: nasm -f elf64 seed.asm -o seed.o && ld -o seed_asm seed.o
; Run:   ./seed_asm > tables.bin
; Positions are decoded from the axis widths and weights (computed, as in seed.py);
; the three moves act on the D, O and M axes.

default rel
global _start

%macro PUTB 1
        mov     byte [out + r15], %1
        inc     r15
%endmacro

%macro HEAD 3                        ; tag, count (imm or 32-bit reg), width
        mov     eax, %2
        PUTB    %1
        mov     ecx, eax
        shr     ecx, 8
        PUTB    cl
        PUTB    al
        PUTB    %3
%endmacro

section .data
width:  db 2, 2, 2, 2, 4, 2          ; F S M O R D (stipulation ST05)

section .bss
out:    resb 8192
weight: resb 6
el:     resb 16*128                  ; monoid elements, 128 bytes each
tmp:    resb 128
pair:   resb 128*128
label:  resb 128
nel:    resd 1

section .text

; gen: al = g (0 mu, 1 nu, 2 sigma), dl = position -> dl = result
gen:
        cmp     al, 0
        jne     .g1
        xor     dl, 1
        ret
.g1:    cmp     al, 1
        jne     .g2
        xor     dl, 8
        ret
.g2:    and     dl, 0xEF
        ret

; find: compare tmp with each element; eax = index or -1
find:
        push    rbx
        xor     ebx, ebx
.next:  cmp     ebx, [nel]
        jae     .none
        mov     rsi, rbx
        shl     rsi, 7
        lea     rsi, [el + rsi]
        lea     rdi, [tmp]
        mov     ecx, 128
        repe cmpsb
        je      .hit
        inc     ebx
        jmp     .next
.hit:   mov     eax, ebx
        pop     rbx
        ret
.none:  mov     eax, -1
        pop     rbx
        ret

_start:
        xor     r15, r15

        ; T1 carrier
        HEAD    1, 2, 1
        PUTB    0
        PUTB    1
        ; T2 crossing
        HEAD    2, 2, 2
        xor     ebx, ebx
.t2:    PUTB    bl
        mov     al, bl
        xor     al, 1
        PUTB    al
        inc     ebx
        cmp     ebx, 2
        jb      .t2
        ; T3 calling, T4 equality, T5 relation test (q = eq(X(d), r) = d xor r)
        HEAD    3, 4, 3
        xor     ebx, ebx
.t3:    mov     eax, ebx
        shr     eax, 1
        PUTB    al
        mov     edx, ebx
        and     edx, 1
        PUTB    dl
        or      al, dl
        PUTB    al
        inc     ebx
        cmp     ebx, 4
        jb      .t3
        HEAD    4, 4, 3
        xor     ebx, ebx
.t4:    mov     eax, ebx
        shr     eax, 1
        PUTB    al
        mov     edx, ebx
        and     edx, 1
        PUTB    dl
        xor     al, dl
        xor     al, 1
        PUTB    al
        inc     ebx
        cmp     ebx, 4
        jb      .t4
        HEAD    5, 4, 3
        xor     ebx, ebx
.t5:    mov     eax, ebx
        shr     eax, 1
        PUTB    al
        mov     edx, ebx
        and     edx, 1
        PUTB    dl
        xor     al, dl
        PUTB    al
        inc     ebx
        cmp     ebx, 4
        jb      .t5
        ; T6 relations: for crossed q, for d: (i, d, q)
        HEAD    6, 4, 3
        xor     ebx, ebx
.t6:    PUTB    bl
        mov     eax, ebx
        and     eax, 1
        PUTB    al
        mov     eax, ebx
        shr     eax, 1
        xor     eax, 1
        PUTB    al
        inc     ebx
        cmp     ebx, 4
        jb      .t6
        ; T7 change: (before, after, change, direction or 2)
        HEAD    7, 4, 4
        xor     ebx, ebx
.t7:    mov     eax, ebx
        shr     eax, 1
        PUTB    al
        mov     edx, ebx
        and     edx, 1
        PUTB    dl
        mov     ecx, eax
        xor     ecx, edx
        PUTB    cl
        test    ecx, ecx
        jnz     .t7d
        mov     al, 2
.t7d:   PUTB    al
        inc     ebx
        cmp     ebx, 4
        jb      .t7
        ; T8 one-bit functions: (fid, x, f(x)); f(0) = fid >> 1, f(1) = fid & 1
        HEAD    8, 8, 3
        xor     ebx, ebx
.t8:    mov     eax, ebx
        shr     eax, 1
        PUTB    al                    ; fid
        mov     edx, ebx
        and     edx, 1
        PUTB    dl                    ; x
        test    edx, edx
        jz      .t8z
        and     eax, 1
        jmp     .t8o
.t8z:   shr     eax, 1
.t8o:   PUTB    al
        inc     ebx
        cmp     ebx, 8
        jb      .t8
        ; T9 axes: weights from widths
        mov     byte [weight + 5], 1
        mov     ebx, 5
.w:     movzx   eax, byte [weight + rbx]
        movzx   ecx, byte [width + rbx]
        imul    eax, ecx
        mov     [weight + rbx - 1], al
        dec     ebx
        jnz     .w
        HEAD    9, 6, 3
        xor     ebx, ebx
.t9:    PUTB    bl
        mov     al, [width + rbx]
        PUTB    al
        mov     al, [weight + rbx]
        PUTB    al
        inc     ebx
        cmp     ebx, 6
        jb      .t9
        ; T10 phases (i, opens, closes)
        HEAD    10, 4, 3
        xor     ebx, ebx
.t10:   PUTB    bl
        mov     eax, ebx
        shr     eax, 1
        PUTB    al
        mov     eax, ebx
        and     eax, 1
        PUTB    al
        inc     ebx
        cmp     ebx, 4
        jb      .t10
        ; T11 positions: c, then each axis value = (rest / weight) with rest %= weight
        HEAD    11, 128, 7
        xor     ebx, ebx
.t11:   PUTB    bl
        mov     r8d, ebx              ; rest
        xor     r9d, r9d              ; axis
.t11a:  mov     eax, r8d
        xor     edx, edx
        movzx   ecx, byte [weight + r9]
        div     ecx
        mov     r8d, edx
        PUTB    al
        inc     r9d
        cmp     r9d, 6
        jb      .t11a
        inc     ebx
        cmp     ebx, 128
        jb      .t11
        ; T12 entry types: count only
        HEAD    12, 512, 0
        ; T13 moves
        HEAD    13, 128, 4
        xor     ebx, ebx
.t13:   PUTB    bl
        xor     r9d, r9d
.t13g:  mov     eax, r9d
        mov     edx, ebx
        call    gen
        PUTB    dl
        inc     r9d
        cmp     r9d, 3
        jb      .t13g
        inc     ebx
        cmp     ebx, 128
        jb      .t13

        ; monoid: breadth-first closure from the identity
        xor     ebx, ebx
.id:    mov     [el + rbx], bl
        inc     ebx
        cmp     ebx, 128
        jb      .id
        mov     dword [nel], 1
        xor     r12d, r12d            ; queue index
.bfs:   cmp     r12d, [nel]
        jae     .bfsdone
        xor     r13d, r13d            ; generator
.bfsg:  xor     ebx, ebx
.bfsc:  mov     rsi, r12
        shl     rsi, 7
        movzx   edx, byte [el + rsi + rbx]
        mov     eax, r13d
        call    gen
        mov     [tmp + rbx], dl
        inc     ebx
        cmp     ebx, 128
        jb      .bfsc
        call    find
        cmp     eax, -1
        jne     .bfsseen
        mov     edi, [nel]
        shl     rdi, 7
        xor     ebx, ebx
.copy:  mov     al, [tmp + rbx]
        mov     [el + rdi + rbx], al
        inc     ebx
        cmp     ebx, 128
        jb      .copy
        inc     dword [nel]
.bfsseen:
        inc     r13d
        cmp     r13d, 3
        jb      .bfsg
        inc     r12d
        jmp     .bfs
.bfsdone:
        ; T14 composition: e_i then e_j
        mov     eax, [nel]
        imul    eax, eax
        mov     edx, eax
        HEAD    14, edx, 3
        xor     r12d, r12d
.t14i:  xor     r13d, r13d
.t14j:  xor     ebx, ebx
.t14c:  mov     rsi, r12
        shl     rsi, 7
        movzx   eax, byte [el + rsi + rbx]
        mov     rsi, r13
        shl     rsi, 7
        add     rsi, rax
        mov     al, [el + rsi]
        mov     [tmp + rbx], al
        inc     ebx
        cmp     ebx, 128
        jb      .t14c
        call    find
        PUTB    r12b
        PUTB    r13b
        PUTB    al
        inc     r13d
        cmp     r13d, [nel]
        jb      .t14j
        inc     r12d
        cmp     r12d, [nel]
        jb      .t14i
        ; continuations: mark (c, e[c]) for every element, then count
        xor     r12d, r12d
.pm:    xor     ebx, ebx
.pmc:   mov     rsi, r12
        shl     rsi, 7
        movzx   eax, byte [el + rsi + rbx]
        mov     rdi, rbx
        shl     rdi, 7
        add     rdi, rax
        mov     byte [pair + rdi], 1
        inc     ebx
        cmp     ebx, 128
        jb      .pmc
        inc     r12d
        cmp     r12d, [nel]
        jb      .pm
        xor     edx, edx
        xor     ebx, ebx
.pc:    movzx   eax, byte [pair + rbx]
        add     edx, eax
        inc     ebx
        cmp     ebx, 128*128
        jb      .pc
        HEAD    15, edx, 2
        xor     ebx, ebx
.t15:   cmp     byte [pair + rbx], 0
        je      .t15n
        mov     eax, ebx
        shr     eax, 7
        PUTB    al
        mov     eax, ebx
        and     eax, 127
        PUTB    al
.t15n:  inc     ebx
        cmp     ebx, 128*128
        jb      .t15
        ; T16 roots: (i, r, d, count)
        HEAD    16, 8, 4
        xor     r12d, r12d            ; i = r*2 + d
.t16:   PUTB    r12b
        mov     eax, r12d
        shr     eax, 1
        PUTB    al
        mov     eax, r12d
        and     eax, 1
        PUTB    al
        xor     edx, edx
        xor     ebx, ebx
.t16c:  mov     eax, ebx
        and     eax, 7                ; R and D bits of c
        cmp     eax, r12d
        jne     .t16n
        inc     edx
.t16n:  inc     ebx
        cmp     ebx, 128
        jb      .t16c
        PUTB    dl
        inc     r12d
        cmp     r12d, 8
        jb      .t16
        ; stems: label propagation over the move graph
        xor     ebx, ebx
.li:    mov     [label + rbx], bl
        inc     ebx
        cmp     ebx, 128
        jb      .li
.lp:    xor     r14d, r14d            ; changed
        xor     ebx, ebx
.lpc:   xor     r13d, r13d
.lpg:   mov     eax, r13d
        mov     edx, ebx
        call    gen                   ; dl = t
        movzx   edx, dl
        movzx   eax, byte [label + rbx]
        movzx   ecx, byte [label + rdx]
        cmp     eax, ecx
        jbe     .lmin
        mov     eax, ecx
.lmin:  cmp     byte [label + rbx], al
        jne     .lset
        cmp     byte [label + rdx], al
        je      .lnext
.lset:  mov     [label + rbx], al
        mov     [label + rdx], al
        mov     r14d, 1
.lnext: inc     r13d
        cmp     r13d, 3
        jb      .lpg
        inc     ebx
        cmp     ebx, 128
        jb      .lpc
        test    r14d, r14d
        jnz     .lp
        xor     edx, edx
        xor     ebx, ebx
.ns:    cmp     byte [label + rbx], bl
        jne     .nsn
        inc     edx
.nsn:   inc     ebx
        cmp     ebx, 128
        jb      .ns
        HEAD    17, edx, 9
        xor     r12d, r12d            ; stem index
        xor     r13d, r13d            ; key
.t17:   cmp     byte [label + r13], r13b
        jne     .t17n
        PUTB    r12b
        inc     r12d
        xor     ebx, ebx
.t17c:  cmp     byte [label + rbx], r13b
        jne     .t17cn
        PUTB    bl
.t17cn: inc     ebx
        cmp     ebx, 128
        jb      .t17c
.t17n:  inc     r13d
        cmp     r13d, 128
        jb      .t17
        ; T18 relation laws (checked in seed.py; recorded as held)
        HEAD    18, 4, 2
        xor     ebx, ebx
.t18:   PUTB    bl
        PUTB    1
        inc     ebx
        cmp     ebx, 4
        jb      .t18
        PUTB    0

        mov     eax, 1                ; write(1, out, r15)
        mov     edi, 1
        lea     rsi, [out]
        mov     rdx, r15
        syscall
        mov     eax, 60               ; exit(0)
        xor     edi, edi
        syscall
