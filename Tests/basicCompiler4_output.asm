.data
n: .word 0
total: .word 0

.text
.globl main
main:
    li $t0, 4
    sw $t0, n
    li $t1, 0
    sw $t1, total
L1:
    lw $t2, n
    li $t3, 0
    sgt $t4, $t2, $t3
    beq $t4, $zero, L2
    lw $t5, total
    lw $t6, n
    add $t7, $t5, $t6
    sw $t7, total
    lw $t8, n
    li $t9, 1
    sub $t0, $t8, $t9
    sw $t0, n
    j L1
L2:
    lw $t1, total
    move $a0, $t1
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall
