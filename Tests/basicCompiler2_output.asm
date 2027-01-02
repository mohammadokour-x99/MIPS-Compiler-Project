.data
values: .space 20
i: .word 0
total: .word 0

.text
.globl main
main:
    li $t0, 0
    sw $t0, total
    li $t1, 0
    sw $t1, i
L1:
    lw $t2, i
    li $t3, 5
    slt $t4, $t2, $t3
    beq $t4, $zero, L2
    lw $t5, i
    li $t6, 2
    mul $t7, $t5, $t6
    lw $t8, i
    sll $t9, $t8, 2
    la $t0, values
    add $t0, $t0, $t9
    sw $t7, 0($t0)
    lw $t1, total
    lw $t2, i
    sll $t3, $t2, 2
    la $t4, values
    add $t4, $t4, $t3
    lw $t5, 0($t4)
    add $t6, $t1, $t5
    sw $t6, total
    lw $t7, i
    li $t8, 1
    add $t9, $t7, $t8
    sw $t9, i
    j L1
L2:
    lw $t0, total
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall
