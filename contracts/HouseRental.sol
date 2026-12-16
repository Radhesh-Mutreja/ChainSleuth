// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// @title HouseRental
/// @notice Educational rental-payment state machine. Not a production tenancy agreement.
contract HouseRental {
    address payable public landlord;
    address public tenant;
    uint256 public rent;
    bool public isRented;
    uint256 public lastPaid;

    event Rented(address indexed tenant, uint256 rent);
    event RentPaid(address indexed tenant, uint256 amount, uint256 timestamp);
    event Vacated(address indexed tenant);
    event RentUpdated(uint256 newRent);

    constructor(uint256 initialRent) {
        require(initialRent > 0, "Rent must be positive");
        landlord = payable(msg.sender);
        rent = initialRent;
    }

    modifier onlyLandlord() {
        require(msg.sender == landlord, "Only landlord");
        _;
    }

    modifier onlyTenant() {
        require(msg.sender == tenant, "Only tenant");
        _;
    }

    function rentHouse() external {
        require(!isRented, "Already rented");
        require(msg.sender != landlord, "Landlord cannot rent own house");
        tenant = msg.sender;
        isRented = true;
        emit Rented(msg.sender, rent);
    }

    function payRent() external payable onlyTenant {
        require(msg.value == rent, "Send exact rent");
        lastPaid = block.timestamp;
        (bool success, ) = landlord.call{value: msg.value}("");
        require(success, "Payment failed");
        emit RentPaid(msg.sender, msg.value, block.timestamp);
    }

    function vacate() external onlyTenant {
        address formerTenant = tenant;
        tenant = address(0);
        isRented = false;
        emit Vacated(formerTenant);
    }

    function setRent(uint256 newRent) external onlyLandlord {
        require(!isRented, "Cannot change rent while occupied");
        require(newRent > 0, "Rent must be positive");
        rent = newRent;
        emit RentUpdated(newRent);
    }
}
