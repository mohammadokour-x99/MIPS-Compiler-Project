.data
x: .word 0
y: .word 0
answer: .word 0

.text
.globl main
main:
    li $t0, 8
    sw $t0, x
    li $t1, 5
    sw $t1, y
    lw $t2, x
    lw $t3, y
    sge $t4, $t2, $t3
    beq $t4, $zero, L1
    lw $t5, x
    sw $t5, answer
    j L2
L1:
    lw $t6, y
    sw $t6, answer
L2:
    lw $t7, answer
    move $a0, $t7
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    lw $t8, x
    lw $t9, y
    sgt $t0, $t8, $t9
    beq $t0, $zero, L3
    lw $t2, x
    move $t1, $t2
    j L4
L3:
    lw $t3, y
    move $t1, $t3
L4:
    sw $t1, answer
    lw $t4, answer
    move $a0, $t4
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall
