#include <iostream>
#include <fstream>
#include <string>
#include <chrono>
#include <vector>

using namespace std;

bool isdecimal(string &text) {
	if (text.length() == 0) {
        return false;
    }
	for (int i = 0; i < text.length(); i++) {
        if (text[i] < '0' || text[i] > '9') {
            return false;
        }
    }
    return true;
}

int main()
{
	//vector<string> data;
    int size = 100000;
	string* data = new string[size];
    int decimal = 0, iterations = 1;
    ifstream myfile;
    ofstream outfile("outputcpp.txt");
    string text = "";
    myfile.open("input2.txt");
    int i = 0;
    while (myfile) {
        getline(myfile, text);
		//data.push_back(text);
		data[i++] = text;
    }
	myfile.close();
    auto startTime = chrono::high_resolution_clock::now();
   // while (data.size() > 0) {
    i = 0;
    while (i < size) {
        //text = data.back();
        //data.pop_back();
		text = data[i++];
        if (isdecimal(text)) {
            //cout << text << endl;
            decimal++;
            //outfile << text << endl;
        }
    }
    auto endTime = chrono::high_resolution_clock::now();
	cout << "Execution time: " << chrono::duration_cast<chrono::nanoseconds>(endTime - startTime).count() << " ns" << endl;
	cout << "There are " << decimal << " decimal numbers in the file." << endl;
}
