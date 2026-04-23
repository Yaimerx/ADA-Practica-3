#include <stdio.h>
#include <limits.h>

int max2(int a, int b) {
    return (a > b) ? a : b;
}

int max3(int a, int b, int c) {
    return max2(max2(a, b), c);
}

int max_cruce(int arr[], int inicio, int medio, int fin) {

    int suma_izquierda = INT_MIN;
    int suma = 0;
    
    for (int i = medio; i >= inicio; i--) {
        suma += arr[i];
        if (suma > suma_izquierda) {
            suma_izquierda = suma;
        }
    }

    int suma_derecha = INT_MIN;
    suma = 0;
    
    for (int i = medio + 1; i <= fin; i++) {
        suma += arr[i];
        if (suma > suma_derecha) {
            suma_derecha = suma;
        }
    }

    return suma_izquierda + suma_derecha;
}

int suma_maxima_subarreglo(int arr[], int inicio, int fin) {
  
    if (inicio == fin) {
        return arr[inicio];
    }

    int medio = (inicio + fin) / 2;
    int max_izq = suma_maxima_subarreglo(arr, inicio, medio);
    int max_der = suma_maxima_subarreglo(arr, medio + 1, fin);
    int max_cruzado = max_cruce(arr, inicio, medio, fin);
    return max3(max_izq, max_der, max_cruzado);
}

int main() {

    int arr[] = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
    int n = sizeof(arr) / sizeof(arr[0]);
    int suma_maxima = suma_maxima_subarreglo(arr, 0, n - 1);
    printf("La suma maxima del subarreglo es: %d\n", suma_maxima);

    return 0;
}