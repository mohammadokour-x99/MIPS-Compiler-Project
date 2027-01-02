.data
n: .word 0
answer: .word 0
x: .word 0

.text
.globl main
main:
    li $t0, 6
    sw $t0, n
    lw $t1, n
    move $a0, $t1
    jal square
    move $t2, $v0
    sw $t2, answer
    lw $t3, answer
    move $a0, $t3
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall
square:
    sw $a0, x
    lw $t4, x
    lw $t5, x
    mul $t6, $t4, $t5
    move $v0, $t6
    j RET1
    li $v0, 0
RET1:
    jr $ra
