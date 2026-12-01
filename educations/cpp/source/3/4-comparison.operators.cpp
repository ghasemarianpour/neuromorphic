#include <iostream>
using namespace std;
int main()
{
    int m, n;
    cout << "Enter two integers: "; cin >> m >> n;
    if (m < n) cout << m << " is the minimum.\n";
    else cout << n << " is the minimum.";
    return 0;
}