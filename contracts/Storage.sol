// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// @title Storage
/// @notice Minimal state-storage demonstration for Remix IDE.
contract Storage {
    uint256 private number;

    event NumberStored(address indexed caller, uint256 value);

    function store(uint256 num) external {
        number = num;
        emit NumberStored(msg.sender, num);
    }

    function retrieve() external view returns (uint256) {
        return number;
    }
}
