#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stddef.h>

int main() {
    FILE *fptr = fopen("input.txt", "r");

    char buffer[1024];
    fgets(buffer, sizeof(buffer), fptr);
    char *ptr = strchr(buffer, '\n');
    ptrdiff_t length = ptr - buffer;

    if (fseek(fptr, 0L, SEEK_SET) != 0) {
        perror("Failed to reset file pointer");
    }

    char** arr = malloc(sizeof(char*) * length);
    for(uint i = 0; i<length; i++) {
        arr[i] = malloc(sizeof(char) * length);

        fgets(buffer, sizeof(buffer), fptr);
        memcpy(arr[i], buffer, length);
    }

    uint count = 0;
    for(uint i = 0; i<length; i++) {
        for(uint j = 0; j<length; j++) {
            // find the top left corner
            if (arr[i][j] == '#') {
                // go right til we find the top right
                for (uint index = j+1; index<length; index++) {
                    if (arr[i][index] == '#') {
                        // if the other 2 corners exist, increase count
                        if ((i + index - j) < length) {
                            if(arr[i+index-j][j] == '#' && arr[i+index-j][index] == '#') {
                                count ++;
                            }
                        }
                    }
                }
            }
        }
    }

    printf("%u\n", count);


    printf("======\n");

    count = 0;
    for(uint i = 0; i<length; i++) {
        for(uint j = 0; j<length; j++) {
            // find the top left corner
            if (arr[i][j] == '#') {
                // grid aligned
                for (uint index = j+1; index<length; index++) {
                    if (arr[i][index] == '#') {
                        // if the other 2 corners exist, increase count
                        if ((i + index - j) < length) {
                            if(arr[i+index-j][j] == '#' && arr[i+index-j][index] == '#') {
                                count ++;
                            }
                        }
                    }
                }

                // weird unaligned
                for (int addi = 1; i + addi < length; addi++) {
                    for (int addj = 1; j + addj < length; addj++) {
                        // bottom right
                        if (arr[i + addi][j + addj] == '#') {
                            // bottom left
                            if((i + addi + addj < length) && (j + addj - addi < length) &&
                            (i + addi + addj >= 0) && (j + addj - addi >= 0) && 
                            (arr[i + addi + addj][j + addj - addi] == '#')) {
                                // top right
                                if((i + addi + addj - addi < length) && (j + addj - addi - addj < length) &&
                                (i + addi + addj - addi >= 0) && (j + addj - addi - addj >= 0) &&
                                arr[i + addi + addj - addi][j + addj - addi - addj] == '#') {
                                    count ++;
                                }
                            } 
                        }
                    }
                }
            }
        }
    }

    printf("%u\n", count);

    for(uint i = 0; i<length; i++) {
        free(arr[i]);
    }
    free(arr);

    return 0;
}