const arr = [1,2,3,4,6]

let n = arr.length + 1
console.log(n);

let expected = n * (n+1)/2;
console.log(expected);


let actual = arr.reduce((a,b)=>a+b,0);
console.log(actual);


console.log(expected - actual);
