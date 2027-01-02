.data
a: .word 0
b: .word 0
i: .word 0
total: .word 0
arr: .space 20
index: .word 0
result: .word 0
x: .word 0
y: .word 0

.text
.globl main
main:
    li $t0, 3
    sw $t0, a
    li $t1, 5
    sw $t1, b
    lw $t2, a
    lw $t3, b
    slt $t4, $t2, $t3
    beq $t4, $zero, L1
    li $t5, 1
    move $a0, $t5
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    j L2
L1:
    li $t6, 0
    move $a0, $t6
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
L2:
    lw $t7, a
    lw $t8, b
    sgt $t9, $t7, $t8
    beq $t9, $zero, L3
    li $t0, 1
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    j L4
L3:
    li $t1, 0
    move $a0, $t1
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
L4:
    lw $t2, a
    lw $t3, b
    sle $t4, $t2, $t3
    beq $t4, $zero, L5
    li $t5, 1
    move $a0, $t5
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    j L6
L5:
    li $t6, 0
    move $a0, $t6
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
L6:
    lw $t7, a
    lw $t8, b
    sge $t9, $t7, $t8
    beq $t9, $zero, L7
    li $t0, 1
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    j L8
L7:
    li $t1, 0
    move $a0, $t1
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
L8:
    lw $t2, a
    lw $t3, b
    seq $t4, $t2, $t3
    beq $t4, $zero, L9
    li $t5, 1
    move $a0, $t5
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    j L10
L9:
    li $t6, 0
    move $a0, $t6
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
L10:
    lw $t7, a
    lw $t8, b
    sne $t9, $t7, $t8
    beq $t9, $zero, L11
    li $t0, 1
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    j L12
L11:
    li $t1, 0
    move $a0, $t1
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
L12:
    li $t2, 1
    li $t3, 2
    add $t4, $t2, $t3
    sw $t4, index
    lw $t5, a
    li $t6, 2
    add $t7, $t5, $t6
    lw $t8, b
    li $t9, 1
    sub $t0, $t8, $t9
    mul $t1, $t7, $t0
    lw $t2, index
    sll $t3, $t2, 2
    la $t4, arr
    add $t4, $t4, $t3
    sw $t1, 0($t4)
    lw $t5, index
    sll $t6, $t5, 2
    la $t7, arr
    add $t7, $t7, $t6
    lw $t8, 0($t7)
    move $a0, $t8
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $t9, 0
    sw $t9, total
    li $t0, 0
    sw $t0, i
L13:
    lw $t1, i
    li $t2, 0
    slt $t3, $t1, $t2
    beq $t3, $zero, L14
    lw $t4, total
    li $t5, 1
    add $t6, $t4, $t5
    sw $t6, total
    lw $t7, i
    li $t8, 1
    add $t9, $t7, $t8
    sw $t9, i
    j L13
L14:
    lw $t0, total
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    lw $t1, a
    lw $t2, b
    add $t3, $t1, $t2
    lw $t4, b
    lw $t5, a
    sub $t6, $t4, $t5
    mul $t7, $t3, $t6
    li $t8, 2
    add $t9, $t7, $t8
    sw $t9, result
    lw $t0, result
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $t1, 3
    li $t2, 5
    move $a0, $t1
    move $a1, $t2
    jal add
    move $t3, $v0
    move $a0, $t3
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall
add:
    sw $a0, x
    sw $a1, y
    lw $t4, x
    lw $t5, y
    add $t6, $t4, $t5
    move $v0, $t6
    j RET15
    li $v0, 0
RET15:
    jr $ra
