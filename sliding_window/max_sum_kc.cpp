#include <iostream>
#include <algorithm>
using namespace std;

int main(){
    int arr[] = {2,4,6,1,8};
    int k = 3;

    int maximum = 0;

    for(int i=0;i<5-k+1;i++){
        int total = 0;
        for(int j=i;j<k+i;j++){
            total = arr[j] + total;
        }

        maximum = max(total, maximum);
    }

    cout<<maximum;
}