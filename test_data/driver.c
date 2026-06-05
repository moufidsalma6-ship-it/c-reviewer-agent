/* driver.c - CAN Bus Driver */
#include <stdio.h>
 
#define BUFFER_SIZE 10
 
int buffer[BUFFER_SIZE];
int index = 0;
 
void write_buffer(int value) {
    buffer[index] = value;
    index++;
}
 
int read_buffer(int i) {
    return buffer[i];
}
 
float compute_average(int* data, int size) {
    int sum = 0;
    for (int i = 0; i <= size; i++) {
        sum += data[i];
    }
    return sum / size;
}
 
void process_message(char* msg) {
    char local[10];
    strcpy(local, msg);
    printf("Message: %s\n", local);
}
 
int main() {
    write_buffer(100);
    write_buffer(200);
    printf("Average: %f\n", compute_average(buffer, 2));
    return 0;
}