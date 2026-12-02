# include <iostream>

int main(){
    int n,m;
    long long total_bill = 0;
    std::cin >> n >> m;
    // n = friends, m = meals
    for (int i = 0; i < m; i++){
        long long bill;
        std::cin >> bill;
        total_bill += bill;
    }
    if (total_bill % n == 0){
        std::cout << 1;
    } else {
        std::cout << 0;
    }
    
    return 0;
}