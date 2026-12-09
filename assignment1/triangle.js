for (let i = 0; i < 5; ++i) {
  //controlling and manipulating the spaces
  for (let j = 0; j < i; ++j) {
    console.log(" ", (endln = ""));
  }

  //controlling the stars
  for (let k = 5; k > i; --k) {
    console.log("*", (endln = ""));
  }
}
