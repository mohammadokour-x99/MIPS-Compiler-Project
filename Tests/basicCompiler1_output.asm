.data
a: .word 0
b: .word 0
result: .word 0

.text
.globl main
main:
    li $t0, 3
    sw $t0, a
    li $t1, 4
    sw $t1, b
    lw $t2, a
    li $t3, 2
    add $t4, $t2, $t3
    lw $t5, b
    mul $t6, $t4, $t5
    sw $t6, result
    lw $t7, result
    move $a0, $t7
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall
