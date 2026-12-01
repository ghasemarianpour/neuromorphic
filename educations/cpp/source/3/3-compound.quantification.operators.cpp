#include <iostream>
using namespace std;
int main()
{
	int n = 22;
	cout << "n = " << n << endl;
	n += 9;
	cout << "After n += 9 : n = " << n << endl;
	n -= 5;
	cout << "After n -= 5 : n = " << n << endl;
	n *= 2;
	cout << "After n *= 2 : n = " << n << endl;
	n /= 3;
	cout << "After n /= 3 : n = " << n << endl;
	n %= 7;
	cout << "After n %= 7 : n = " << n;
	return 0;
}